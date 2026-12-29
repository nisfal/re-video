---
name: shorts-retention-hook
description: Pre-production concept filter, 0-1 second Mute Test, and anti-1K-view-jail checklist for YouTube Shorts, TikTok, and Reels. Use BEFORE writing any short-form script, storyboard, or 2.5D scene, or when auditing why a channel is stuck at ~1,000 views.
---

# Shorts Retention Hook & Anti-1K-View-Jail Protocol

## Overview

Most Shorts die at **~1,000 views** because YouTube's initial seed audience swipes away in the **first 1–2 seconds**, or because the channel jumps between unrelated topics so the algorithm cannot match a consistent audience.

Based on empirical testing across 3,000+ Shorts, **77% of view performance variance comes from repeatable concept clarity and Second 0–1 visual pull**—NOT upload time, upload frequency, or forcing 45–60s duration.

## When to Use

Activate this skill **before** scripting or storyboarding any new Short, or when auditing/remaking an underperforming Short:
- Designing a new episode idea or series pillar
- Writing the opening 0–3 seconds (`Frame 0` + `Shot 1`)
- Deciding video duration and pacing
- Verifying rendered keyframes in headless Playwright (`Mute Test`)
- Planning follow-up episodes after a video outperforms channel median

---

## Gate 1: The 0–1 Second "Mute Test" (MANDATORY)

Before writing `Shot 2`, verify `Shot 1` (`t = 0.0s–1.5s`) **with audio completely muted**:

1. **Instant Visual Readability:** Looking at `Frame 0` (`t = 0.0s–0.5s`) alone without sound, can a stranger immediately see **who/what is on screen** and **what weird/tense thing is happening**?
2. **In Medias Res (Climax/Anomaly First):** Place the **strangest, highest-stakes, or most visually shocking moment** in Second 0–1. Never open with a calm setup, title card, or lecturing narrator; explanation always comes *after* the visual anomaly.
3. **Visual Curiosity Gap:** There must be an unanswered visual question in Frame 0–1 (e.g., *a second Earth looming over a city pier*, *a policeman's handcuffs dropping before a green passport*, *a boiling jet-boot suit plummeting 3 seconds after takeoff*).

| Weak Opening (Stuck at 1K) | Strong Opening (Passes Mute Test) |
|---|---|
| Two planets floating in black space with a text banner | Character holding coffee on a city pier as a giant Second Earth fills the sky and coffee floats upward |
| Static character standing next to a floating passport | Police siren flashing at a night barricade, angry cop holding handcuffs as a diplomat steps out of a black sedan |
| Narrator reading a textbook definition over a diagram | Midnight urgent video call demanding Rp 50M while character's finger hovers 1 cm above `KIRIM UANG` |

---

## Gate 2: The 77% Rule — Repeatable 1-Second Concept

Animation style alone does **not** break 1K view jail—**concept clarity and series consistency** drive 77% of performance.

- **1-Second Graspable Premise:** Every Short must fit a recognizable, instantly understood concept pattern (e.g., *"Sains nyata di balik skenario ekstrem/pop-culture"* or *"Fakta tersembunyi di balik hal sehari-hari"*).
- **Avoid Random Topic-Hopping:** Do not bounce chaotically across unrelated niches on the same channel (e.g., horror → fish farming → holiday trivia → sci-fi → comedy). Anchor episodes inside **1–2 clear series pillars** with distinct stories per episode.
- **3× Median Replication Rule (Viral Momentum):**
  - Measure channel baseline using the **median** of the last 20 Shorts (sort by views, take #10—never the mean).
  - Any video hitting **≥3×–5× median** is a **channel viral hit** and doubles the viral odds of the next 5 uploads.
  - When a concept wins, produce **5 consecutive follow-up episodes** using the **same winning concept + opening structure** with new stories.
  - If 20–30 Shorts fail to break out, pivot the **concept**, not upload time or hashtags.

---

## Gate 3: Story-Fit Duration (Zero Artificial Padding)

- Never pad a Short to hit an arbitrary 45–60s target; padded Shorts retain *worse*.
- Fit runtime strictly to the story beats (**typically `25–42 seconds`**): cut every redundant explanation, filler phrase, and repeated beat.
- Pair with `tight-dialogue-pacing` (`pack_voiceover.py --trim`) so total silence stays `<10%`.

---

## Gate 4: Anti-Mass-Production & Monetization Safety

YouTube rejects monetization for channels that look mass-produced, templated, or merely reworded clones. Every Short MUST include:
- **Multi-Stage Visual Storytelling:** Minimum **3–4 distinct 3D painterly stages** (never 1 static diorama with swapping text boards).
- **Acting Characters:** Named/distinct 2D Stickman characters with **changing expressions** (`neutral`, `smirk`, `shock`, `panic`, `angry`, `deadpan`) and physical prop interactions—not passive lecturers.
- **Concrete Story Arc:** Character encounters conflict/anomaly → escalation/crisis → 3D cutaway mechanism/plot twist → punchline payoff.

---

## Verification Checklist (Run Before Exporting MP4)

- [ ] **Mute Test (`t = 0.0s–1.0s`):** Inspect `Frame 0` / `act1` PNG without reading narration—is the anomaly/conflict visually obvious in 1 second?
- [ ] **No Lecture Template:** At least 3–4 distinct 3D environments/stages and active character expression changes?
- [ ] **Tight Runtime:** Zero filler lines, trimmed TTS silence `<10%`, duration fits the story (`25–42s`)?
- [ ] **Concept Fit:** Does the premise clearly belong to a repeatable 1-second concept pillar?
