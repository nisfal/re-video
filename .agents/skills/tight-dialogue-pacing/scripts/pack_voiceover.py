#!/usr/bin/env python3
"""
Trim TTS silence and pack tight VOICEOVER_CUES from exact measured MP3 durations.

Usage:
  python .agents/skills/tight-dialogue-pacing/scripts/pack_voiceover.py <audio_dir> --dry-run
  python .agents/skills/tight-dialogue-pacing/scripts/pack_voiceover.py <audio_dir> --trim --gap 0.10 --beats s5,s11
"""

from __future__ import annotations

import argparse
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile


def find_ffmpeg() -> str:
    sys_ffmpeg = shutil.which("ffmpeg")
    if sys_ffmpeg:
        return sys_ffmpeg
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError as exc:
        raise RuntimeError(
            "FFmpeg not found. Install via `pip install imageio-ffmpeg` or system PATH."
        ) from exc


def natural_key(path: pathlib.Path) -> list[int | str]:
    return [int(tok) if tok.isdigit() else tok.lower() for tok in re.split(r"(\d+)", path.stem)]


def probe_audio(ffmpeg_bin: str, mp3_path: pathlib.Path, threshold_db: float = -38.0) -> tuple[float, float]:
    """Return (duration_sec, total_silence_sec) for an audio file via ffmpeg silencedetect."""
    cmd = [
        ffmpeg_bin,
        "-i", str(mp3_path),
        "-af", f"silencedetect=noise={threshold_db}dB:d=0.12",
        "-f", "null", "-",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    stderr = res.stderr

    dur = 0.0
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", stderr)
    if m:
        dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))

    silences = [float(x) for x in re.findall(r"silence_duration:\s*([0-9.]+)", stderr)]
    return dur, sum(silences)


def trim_audio(
    ffmpeg_bin: str,
    src_path: pathlib.Path,
    dst_path: pathlib.Path,
    threshold_db: float,
    max_internal_pause: float,
) -> None:
    """
    Strip leading and trailing silence, and shorten internal pauses longer than
    `max_internal_pause` down to `max_internal_pause` while preserving natural speech.
    """
    # 1) Strip leading silence and cap long internal silences.
    # 2) Reverse, strip trailing silence (now at start), reverse back.
    # 3) Add tiny 15ms fade-in/out to prevent clicks.
    af = (
        f"silenceremove=start_periods=1:start_duration=0.02:start_threshold={threshold_db}dB"
        f":stop_periods=-1:stop_duration={max_internal_pause:.2f}:stop_threshold={threshold_db}dB,"
        f"areverse,"
        f"silenceremove=start_periods=1:start_duration=0.02:start_threshold={threshold_db}dB,"
        f"areverse"
    )
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
        tmp_path = pathlib.Path(tmp.name)

    try:
        cmd = [
            ffmpeg_bin,
            "-y",
            "-loglevel", "error",
            "-i", str(src_path),
            "-af", af,
            "-c:a", "libmp3lame",
            "-b:a", "64k",
            str(tmp_path),
        ]
        subprocess.run(cmd, check=True)
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(tmp_path), str(dst_path))
    finally:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Trim TTS silence and emit tight VOICEOVER_CUES from measured durations."
    )
    parser.add_argument("audio_dir", type=pathlib.Path, help="Folder containing s1.mp3, s2.mp3, ...")
    parser.add_argument("--trim", action="store_true", help="Trim silence from MP3 files")
    parser.add_argument("--dry-run", action="store_true", help="Inspect durations & silence without modifying files")
    parser.add_argument("--out-dir", type=pathlib.Path, default=None, help="Output folder when using --trim (default: in-place)")
    parser.add_argument("--start", type=float, default=0.08, help="Start time of first cue in seconds (default: 0.08)")
    parser.add_argument("--gap", type=float, default=0.10, help="Standard gap between cues in seconds (default: 0.10)")
    parser.add_argument("--beat-gap", type=float, default=0.24, help="Dramatic beat gap after IDs in --beats (default: 0.24)")
    parser.add_argument("--beats", type=str, default="", help="Comma-separated cue IDs that get --beat-gap after them")
    parser.add_argument("--tail", type=float, default=0.40, help="Visual hold after last spoken word (default: 0.40)")
    parser.add_argument("--threshold-db", type=float, default=-38.0, help="Silence threshold in dB (default: -38)")
    parser.add_argument("--max-internal-pause", type=float, default=0.22, help="Cap internal pauses to this duration (default: 0.22s)")
    args = parser.parse_args()

    if not args.audio_dir.is_dir():
        print(f"Error: directory not found: {args.audio_dir}", file=sys.stderr)
        return 1

    mp3_files = sorted(args.audio_dir.glob("*.mp3"), key=natural_key)
    if not mp3_files:
        print(f"Error: no .mp3 files found in {args.audio_dir}", file=sys.stderr)
        return 1

    ffmpeg_bin = find_ffmpeg()
    beat_ids = {b.strip() for b in args.beats.split(",") if b.strip()}

    before_total_dur = 0.0
    before_total_sil = 0.0
    after_total_dur = 0.0
    after_total_sil = 0.0

    cues: list[tuple[str, float, float]] = []
    cursor = args.start

    print(f"Analyzing {len(mp3_files)} clips in {args.audio_dir} ...")
    for mp3 in mp3_files:
        cid = mp3.stem
        dur_before, sil_before = probe_audio(ffmpeg_bin, mp3, args.threshold_db)
        before_total_dur += dur_before
        before_total_sil += sil_before

        target_path = mp3
        if args.trim and not args.dry_run:
            target_path = (args.out_dir / mp3.name) if args.out_dir else mp3
            trim_audio(ffmpeg_bin, mp3, target_path, args.threshold_db, args.max_internal_pause)
            dur_after, sil_after = probe_audio(ffmpeg_bin, target_path, args.threshold_db)
        else:
            dur_after, sil_after = dur_before, sil_before

        after_total_dur += dur_after
        after_total_sil += sil_after

        t_start = round(cursor, 2)
        t_end = round(cursor + dur_after, 2)
        cues.append((cid, t_start, t_end))

        gap = args.beat_gap if cid in beat_ids else args.gap
        cursor = t_end + gap

        delta = dur_after - dur_before
        tag = " [BEAT]" if cid in beat_ids else ""
        print(
            f"  {cid:>5}: {dur_before:5.2f}s (sil {sil_before:4.2f}s) -> "
            f"{dur_after:5.2f}s (sil {sil_after:4.2f}s) [{delta:+5.2f}s]  "
            f"cue {t_start:5.2f}s..{t_end:5.2f}s{tag}"
        )

    total_duration = round(cues[-1][2] + args.tail, 2)
    saved = before_total_dur - after_total_dur
    sil_pct_before = (before_total_sil / before_total_dur * 100.0) if before_total_dur else 0.0
    sil_pct_after = (after_total_sil / after_total_dur * 100.0) if after_total_dur else 0.0

    print("\n--- Summary ---")
    print(f"  Audio before : {before_total_dur:.2f}s (internal/edge silence: {before_total_sil:.2f}s = {sil_pct_before:.1f}%)")
    print(f"  Audio after  : {after_total_dur:.2f}s (internal/edge silence: {after_total_sil:.2f}s = {sil_pct_after:.1f}%)")
    if args.trim and not args.dry_run:
        print(f"  Dead air cut : {saved:.2f}s")

    print("\n--- Ready-to-Paste JS ---")
    print(f"const DURATION = {total_duration:.2f};")
    print("const VOICEOVER_CUES = [")
    for idx, (cid, t_start, t_end) in enumerate(cues):
        comma = "," if idx < len(cues) - 1 else ""
        print(f'  {{ id: "{cid}", t: {t_start:.2f}, end: {t_end:.2f} }}{comma}')
    print("];")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
