---
name: tight-dialogue-pacing
description: Use when writing scripts, dialogues, voiceover narration, TTS audio, or VOICEOVER_CUES timelines for short-form videos where conversations feel slow, wordy, or have noticeable silent gaps and dead air between lines or sentences.
---

# Tight Dialogue & Voiceover Pacing

## Overview

**Zero unintended dead air.** Short-form narration and dialogue lose viewer retention whenever lines ramble or leave `0.5s–2.0s` of empty silence between sentences and cues.

**Core principle:** Tighten the words first, trim TTS silence mechanically second, and derive `VOICEOVER_CUES` from measured trimmed audio durations—never guess timestamps before audio exists.

## When to Use

Use this skill whenever producing or revising short-form video scripts, dialogue turns, `edge-tts` voiceovers, or `VOICEOVER_CUES` / `SUBTITLES` timelines, especially when:
- Voiceover feels slow, flat, or padded with dead air between segments
- Two-character dialogue has awkward pauses between speaker turns
- `edge-tts` inserts `0.7s–1.0s` pauses at periods, question marks, or clip endings
- Supporting two voices (`ardi` and `gadis`) leaves large trailing gaps on the faster voice

Do **not** use for slow meditative/ASMR pieces where long silence is explicitly requested by the user.

## The 4 Sources of Empty Gaps

| Source | Typical Dead Air | Fix |
|---|---|---|
| **Wordy script & fillers** (`nah`, `jadi gini`, `sebenarnya`, `kan?`) | Slows information rate to `<2.2` words/sec | Cut fillers; target `8–15` words per clip (`~3.0–3.6` words/sec) |
| **Multi-sentence TTS clips** (`.`, `?`, `!`, `:`, `—` inside one clip) | `0.80s–0.95s` internal pause per sentence break | Split turns into short 1-sentence clips + compress internal pauses `>0.22s` |
| **Raw `edge-tts` head/tail padding** | `0.20s` head + `0.75s` tail = `~1.0s` per clip | Trim head/tail silence with `scripts/pack_voiceover.py --trim` |
| **Guessed `VOICEOVER_CUES` / dual-voice padding** | `0.60s–2.00s` gap between cues | **Audio-First Packing**: measure trimmed MP3s, pack with `0.08s–0.15s` gaps, equalize secondary voice rate |

## Production Contract (Follow in Order)

### 1. Write Tight Dialogue / Narration Beats

Every segment (`s1`, `s2`, ...) follows this exact shape:
- **Length:** `8–15` words (`~2.2s–4.2s` spoken). Prefer `12–18` snappy clips over `6–8` long paragraphs.
- **One thought per clip:** Split speaker turns and punchlines into separate clip IDs so back-and-forth dialogue feels immediate.
- **Zero throat-clearing:** Delete openers (`Loh,`, `Nah,`, `Jadi begini,`, `Sebenarnya,`, `Coba bayangkan,`) and softeners (`kan?`, `ya`, `kok`, `nih lihat`). Start directly on the conflict, action, or contrast.
- **Punctuation hygiene:** Avoid `...`, `:`, `—`, or multiple `.` inside one clip unless you intentionally want a micro-beat.

**Before (loose, 26 words, 3 internal TTS pauses):**
> "Loh, kok es kopi sachet ini manis banget? Padahal takaran gulanya sama, kan? Beneran sama, nih lihat! Dua gelas kopi sachet identik: satu panas, satu dikasih es batu."

**After (tight, 20 words across 2 snappy turns):**
> `s1` (A): "Kok es kopi ini lebih manis? Gulanya sama persis!"
> `s2` (B): "Sama! Dua gelas kopi sachet identik, beda suhu doang."

### 2. Generate `edge-tts` With Energetic & Matched Rates

`id-ID-GadisNeural` naturally speaks ~10–12% slower than `id-ID-ArdiNeural`. Never pad `VOICEOVER_CUES` to wait for the slower voice—match their speeds at generation time:

| Voice | Recommended `--rate` | Purpose |
|---|---|---|
| `id-ID-ArdiNeural` (`ardi`) | `+10%` to `+14%` | Crisp, energetic Shorts cadence |
| `id-ID-GadisNeural` (`gadis`) | `+16%` to `+20%` | Matches `ardi` clip duration without timeline padding |

*(If a `gadis` clip still differs by `>0.25s`, rely on `playbackRate` / `atempo` in `index.html` and `export_mp4.py` rather than widening cue gaps.)*

### 3. Trim Silence & Pack `VOICEOVER_CUES` (Audio-First)

Run the bundled helper script via Python (never guess `t` and `end` manually):

```powershell
# 1) Inspect dead air on existing audio (read-only)
python .agents/skills/tight-dialogue-pacing/scripts/pack_voiceover.py <slug>/audio/ardi --dry-run

# 2) Trim head/tail silence, compress internal pauses >0.22s, and print packed VOICEOVER_CUES
python .agents/skills/tight-dialogue-pacing/scripts/pack_voiceover.py <slug>/audio/ardi --trim --gap 0.10 --beat-gap 0.24 --beats s5,s11
python .agents/skills/tight-dialogue-pacing/scripts/pack_voiceover.py <slug>/audio/gadis --trim --gap 0.10 --beat-gap 0.24 --beats s5,s11
```

**Gap Budget Rules:**
- **First cue start (`t`):** `0.05s–0.10s` (hook audio hits immediately on Frame 0–3).
- **Standard cue-to-cue gap:** `0.08s–0.15s` (tight breath, zero dead air).
- **Dialogue rapid-fire interruption:** `0.00s–0.05s` (or `-0.05s` slight overlap on interruptions).
- **Intentional dramatic beat (`--beats`):** `0.22s–0.30s` max, reserved **only** for a plot twist, shock reveal, or final punchline (at most 1–2 times per video).
- **Ending hold (`--tail`):** `0.35s–0.50s` after the final spoken word.

### 4. Lock Subtitles & Cuts to Packed Cues

- Divide each `VOICEOVER_CUES` span `[t, end]` cleanly into `SUBTITLES` chunks of `1–4` words with **zero unaddressed blank gaps** between chunks inside the same cue.
- Trigger visual scene cuts on `cue.t` or `0.05s` after `cue.t` (micro L/J-cut) so audio pulls the viewer seamlessly across edits.

## Quick Reference: Target Pacing Metrics

| Metric | Loose (Avoid) | Tight (Target) |
|---|---|---|
| Words per clip | `18–30` words | `8–15` words |
| Clip duration (trimmed) | `6.0s–11.0s` | `2.2s–4.5s` |
| Head/tail silence per MP3 | `0.80s–1.10s` | `<0.04s` |
| Max internal pause inside MP3 | `0.80s–1.00s` | `<=0.22s` |
| Gap between consecutive cues | `0.50s–1.50s` | `0.08s–0.15s` |
| Total silence ratio in video | `25%–40%` | `<10%` |

## Common Mistakes

| Mistake | Why It Fails | Fix |
|---|---|---|
| Writing `VOICEOVER_CUES` before generating MP3s | Guessed slots drift by `0.5s–3.0s`, creating huge dead air or overlap | Always run `edge-tts` → `pack_voiceover.py --trim` → paste generated `VOICEOVER_CUES` |
| Skipping `--trim` because `--rate=+10%` feels fast | `edge-tts` still appends `~0.2s` head and `~0.75s` tail silence regardless of rate | Always run `pack_voiceover.py --trim` on every voice folder |
| Padding `ardi` cues to fit slower `gadis` MP3s | Leaves `1.0s+` dead silence on every cue of the primary `ardi` render | Increase `gadis` TTS `--rate` (`+16%`–`+20%`) or apply `atempo` |
| Putting 2 speakers' lines in one long clip | Forces awkward pauses and breaks lip/expression sync | Give each speaker turn its own clip ID (`s1`, `s2`, `s3`...) |
| Using `0.3s+` gaps after every cue "for breathing room" | Cumulates `4s–6s` of dead air across 15 clips and kills Shorts retention | Default to `0.10s`; use `--beats` for max 1–2 dramatic moments |
