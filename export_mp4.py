#!/usr/bin/env python3
"""
Deterministic 9:16 Full HD MP4 Exporter for re-video (Three.js r186 2.5D Shorts)

Usage:
  python export_mp4.py pabrik-tepung-meledak --voice ardi
  python export_mp4.py kelas-kosong-horor --voice ardi --fps 30
  python export_mp4.py tanpa-buku-panduan/ep01-warkop-sore --voice gadis --fps 30
"""

from __future__ import annotations

import argparse
import functools
import http.server
import pathlib
import re
import shutil
import socketserver
import subprocess
import sys
import threading
import time


def find_ffmpeg() -> str:
    sys_ffmpeg = shutil.which("ffmpeg")
    if sys_ffmpeg:
        return sys_ffmpeg
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError as exc:
        raise RuntimeError(
            "FFmpeg not found. Install via `pip install imageio-ffmpeg` or `winget install Gyan.FFmpeg`."
        ) from exc


def parse_voiceover_cues(html_text: str) -> tuple[list[tuple[str, float]], float]:
    """Extract VOICEOVER_CUES [(id, start_sec), ...] and optional gadis playbackRate from index.html."""
    m = re.search(r"const\s+VOICEOVER_CUES\s*=\s*\[(.*?)\];", html_text, re.S)
    cues: list[tuple[str, float]] = []
    if m:
        block = m.group(1)
        for item in re.finditer(r'id:\s*["\']([^"\']+)["\']\s*,\s*t:\s*([0-9.]+)', block):
            cues.append((item.group(1), float(item.group(2))))

    gadis_rate = 1.0
    rm = re.search(r'this\.mode\s*===\s*["\']gadis["\']\s*\?\s*([0-9.]+)\s*:', html_text)
    if rm:
        gadis_rate = float(rm.group(1))
    return cues, gadis_rate


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:
        pass

    def do_GET(self) -> None:
        if self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        super().do_GET()


def start_local_server(root_dir: pathlib.Path) -> tuple[socketserver.TCPServer, int]:
    handler = functools.partial(QuietHandler, directory=str(root_dir))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def launch_browser(playwright):
    launch_args = [
        "--use-gl=angle",
        "--enable-webgl",
        "--ignore-gpu-blocklist",
        "--hide-scrollbars",
    ]
    for channel in ("chrome", "msedge", None):
        try:
            kwargs = {"headless": True, "args": launch_args}
            if channel:
                kwargs["channel"] = channel
            return playwright.chromium.launch(**kwargs)
        except Exception:
            continue
    raise RuntimeError(
        "Could not launch Chrome/Edge/Chromium. Run `python -m playwright install chromium`."
    )


def build_ffmpeg_cmd(
    ffmpeg_bin: str,
    fps: int,
    duration: float,
    audio_tracks: list[tuple[pathlib.Path, float, float]],
    output_path: pathlib.Path,
) -> list[str]:
    cmd = [
        ffmpeg_bin,
        "-y",
        "-loglevel", "error",
        "-f", "image2pipe",
        "-vcodec", "mjpeg",
        "-r", str(fps),
        "-i", "-",
    ]

    for mp3_path, _, _ in audio_tracks:
        cmd.extend(["-i", str(mp3_path)])

    if audio_tracks:
        filters = []
        mix_labels = []
        for idx, (_, start_sec, tempo) in enumerate(audio_tracks, start=1):
            delay_ms = int(round(start_sec * 1000))
            chain = []
            if abs(tempo - 1.0) > 0.01:
                chain.append(f"atempo={tempo:.3f}")
            chain.append(f"adelay={delay_ms}|{delay_ms}")
            label = f"a{idx}"
            filters.append(f"[{idx}:a]{','.join(chain)}[{label}]")
            mix_labels.append(f"[{label}]")
        filters.append(
            f"{''.join(mix_labels)}amix=inputs={len(audio_tracks)}:duration=longest:normalize=0,apad[aout]"
        )
        cmd.extend([
            "-filter_complex", ";".join(filters),
            "-map", "0:v:0",
            "-map", "[aout]",
            "-c:a", "aac",
            "-b:a", "192k",
            "-t", f"{duration:.3f}",
        ])
    else:
        cmd.extend(["-map", "0:v:0", "-an"])

    cmd.extend([
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "18",
        "-preset", "medium",
        "-movflags", "+faststart",
        str(output_path),
    ])
    return cmd


def export_video(args: argparse.Namespace) -> pathlib.Path:
    from playwright.sync_api import sync_playwright

    target_dir = pathlib.Path(args.folder).resolve()
    index_file = target_dir / "index.html"
    if not index_file.is_file():
        raise FileNotFoundError(f"index.html not found in {target_dir}")

    ffmpeg_bin = find_ffmpeg()
    html_text = index_file.read_text(encoding="utf-8")
    cues, gadis_rate = parse_voiceover_cues(html_text)

    # Resolve output path
    if args.output:
        output_path = pathlib.Path(args.output).resolve()
    else:
        voice_tag = args.voice if args.voice != "none" else "silent"
        output_path = target_dir / f"{target_dir.name}_{voice_tag}.mp4"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Serve workspace locally on an ephemeral port
    httpd, port = start_local_server(target_dir)
    url = f"http://127.0.0.1:{port}/index.html"

    dpr = 2 if args.width >= 900 else 1
    vp_w = args.width // dpr
    vp_h = args.height // dpr

    print(f"[export] Target  : {target_dir.name}")
    print(f"[export] Output  : {output_path}")
    print(f"[export] Video   : {args.width}x{args.height} @ {args.fps} FPS (DPR {dpr})")

    t0 = time.perf_counter()
    try:
        with sync_playwright() as p:
            browser = launch_browser(p)
            context = browser.new_context(
                viewport={"width": vp_w, "height": vp_h},
                device_scale_factor=dpr,
            )
            page = context.new_page()

            console_errors: list[str] = []
            page.on("pageerror", lambda err: console_errors.append(str(err)))
            page.on(
                "console",
                lambda msg: console_errors.append(msg.text) if msg.type == "error" else None,
            )

            page.goto(url, wait_until="networkidle", timeout=60000)
            page.wait_for_function("() => typeof window.__director === 'object'", timeout=30000)

            # Hide player chrome for clean TikTok/Reels/Shorts export
            hide_top = "#top-bar { display: none !important; }" if not args.keep_top_bar else ""
            page.add_style_tag(content=f"""
                html, body {{ margin: 0 !important; padding: 0 !important; overflow: hidden !important; background: #000 !important; }}
                #stage-shell {{
                    width: 100vw !important;
                    height: 100vh !important;
                    max-width: none !important;
                    border-radius: 0 !important;
                    box-shadow: none !important;
                }}
                #hud-controls, #audio-unlock-btn {{ display: none !important; }}
                #subtitle-zone {{ bottom: 10.5% !important; }}
                {hide_top}
            """)
            page.evaluate("() => { window.dispatchEvent(new Event('resize')); window.__director.pause(); }")

            full_duration = float(page.evaluate("() => window.__director.getDuration()"))
            export_duration = min(full_duration, args.max_seconds) if args.max_seconds else full_duration
            total_frames = max(1, int(round(export_duration * args.fps)))

            # Resolve voiceover MP3 tracks that fall inside export_duration
            audio_tracks: list[tuple[pathlib.Path, float, float]] = []
            if args.voice != "none":
                tempo = gadis_rate if args.voice == "gadis" else 1.0
                for cid, start_sec in cues:
                    if start_sec >= export_duration:
                        continue
                    mp3 = target_dir / "audio" / args.voice / f"{cid}.mp3"
                    if mp3.is_file() and mp3.stat().st_size > 500:
                        audio_tracks.append((mp3, start_sec, tempo))

            print(f"[export] Duration: {export_duration:.2f}s ({total_frames} frames) | Voice: {args.voice} ({len(audio_tracks)} clips)")

            ff_cmd = build_ffmpeg_cmd(ffmpeg_bin, args.fps, export_duration, audio_tracks, output_path)
            proc = subprocess.Popen(ff_cmd, stdin=subprocess.PIPE)
            assert proc.stdin is not None

            try:
                for i in range(total_frames):
                    t = min(export_duration, i / args.fps)
                    page.evaluate("(sec) => window.__director.seek(sec)", t)
                    frame_bytes = page.screenshot(type="jpeg", quality=96)
                    proc.stdin.write(frame_bytes)
                    if (i + 1) % max(1, args.fps * 2) == 0 or i + 1 == total_frames:
                        pct = (i + 1) / total_frames * 100.0
                        elapsed = time.perf_counter() - t0
                        print(f"  -> {i + 1}/{total_frames} frames ({pct:5.1f}%) | {elapsed:.1f}s elapsed", flush=True)
            finally:
                proc.stdin.close()
                ret = proc.wait()
                browser.close()

            if ret != 0:
                raise RuntimeError(f"FFmpeg exited with code {ret}")
            if console_errors:
                print(f"[warn] Browser console errors during render: {console_errors[:3]}")
    finally:
        httpd.shutdown()

    size_mb = output_path.stat().st_size / (1024 * 1024)
    print(f"[done] Exported {output_path} ({size_mb:.2f} MB) in {time.perf_counter() - t0:.1f}s")
    return output_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Export re-video Three.js 9:16 animation to MP4.")
    parser.add_argument("folder", help="Path to video folder containing index.html (e.g. pabrik-tepung-meledak)")
    parser.add_argument("--voice", choices=["ardi", "gadis", "none"], default="ardi", help="Narrator voiceover (default: ardi)")
    parser.add_argument("--fps", type=int, default=30, help="Output frame rate (default: 30; use 60 for ultra-smooth)")
    parser.add_argument("--width", type=int, default=1080, help="Output video width (default: 1080)")
    parser.add_argument("--height", type=int, default=1920, help="Output video height (default: 1920)")
    parser.add_argument("--output", "-o", default="", help="Custom output .mp4 path")
    parser.add_argument("--keep-top-bar", action="store_true", help="Keep top chapter/shot badge in exported video")
    parser.add_argument("--max-seconds", type=float, default=0.0, help="Optional: export only first N seconds for quick preview")
    args = parser.parse_args()
    export_video(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
