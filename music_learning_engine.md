# Personal Music Learning & Evolution Engine
> **Architecture Document v4** — For Claude Code / System Reference
> Last updated: 2026-02-21
> Status: Path 2 updated with 3-Route Pre-Test. Full system diagram combined.

---

## The Three-Level Hierarchy

```
Level 1 — PATH 1: Theoretical Discovery     (Pure Logic, no instrument)
                        ↓  Discovery → Practice Candidate
Level 2 — PATH 2: Theory-Mechanics Integration   (Bridge Layer)
                        ↓  Internalized ATP → Creative Tool
Level 3 — PATH 3: Creative Synthesis & AI Collaboration
                        ↓
                   Morning Brief (mirror → intention → fallback schedule)
```

---

## PATH 1 — Theoretical Discovery

**Source:** musictheory.net, articles, external materials

**Flow:**
1. Ingest source material
2. Write raw notes (External Info)
3. Enter Discovery Sandbox — write your own logical deductions, not just copied info
4. Classify insight: Pattern Link (relational) or Original Deduction (generative)
5. Save to Mastery Database with `source: SELF` or `source: EXTERNAL`
6. Package as ATP Candidate → feeds directly into Path 2

---

## PATH 2 — Theory-Mechanics Integration (The Bridge)

### How it works — 3 moments

**Moment 1 — Pre-Test (before touching the guitar)**
A new concept arrives from Path 1. Before practicing, classify what type it is.
This determines which of the 3 routes you take.

---

### The 3 Routes

**Route 1 — Pure Theory Memory**
> Concepts you memorize without needing a guitar.
> e.g. Note names, key signatures, interval formulas, chord spelling.

Process:
- Question: Can you recall it correctly right now?
- YES → already memorized → schedule 14-day reminder, no practice needed
- NO → study and repeat (flashcard, write it out) → retest until confident

---

**Route 2 — Theory + Guitar**
> Theory that you also need to physically locate on the fretboard.
> e.g. Major scale positions, diatonic chords, pentatonic patterns.

Process:
- Question: Can you explain it AND play it?
- YES → both are clear → schedule 14-day reminder
- NO → practice session: play slowly, name notes out loud, record what felt clear and what felt stuck, note BPM reached
- Repeat practice until it feels easier → schedule 14-day reminder

---

**Route 3 — Guitar-Only Skills**
> Techniques with no theory equivalent. Pure physical motion.
> e.g. Hammer-on, pull-off, bend, slide, vibrato.

Process:
- Question: Can you do it cleanly at tempo?
- YES → already clean → schedule 14-day reminder
- NO → technique drill: isolate the motion, slow to fast, record feel and BPM reached
- Repeat drill until clean → schedule 14-day reminder

---

**Moment 2 — Practice Session Record**
After any practice session (Route 2 or Route 3), write a short record:
- What felt clear
- What felt stuck
- BPM reached
- Your own words about what you discovered

This is saved to the Muscle Memory Vault as a session log, not a formal report.

---

**Moment 3 — 14-Day Review**
The same pre-test questions return after 14 days.
- Easy now (low cognitive load) → concept is internalized → move to Muscle Memory Vault → flag as creative tool for Path 3
- Still hard (high cognitive load) → return to Moment 2 and practice again

Graduated concepts enter the Maintenance Queue: reviewed every 14 days to stay sharp.

---

## PATH 3 — Creative Synthesis & AI Collaboration

**Input:** Hummed melodies, lyric fragments, voice memos

**Flow:**
1. Capture raw input (hum / lyric / voice memo)
2. Tag and classify: Mood, Key, BPM, Energy, Theme
3. Save to Creative Seed Vault
4. Check maturity: Fragment (keep capturing) or Draft Ready (send to AI node)
5. AI Collaboration → chord suggestions, harmony, arrangement
6. Save completed work to Song Project Vault

**Receives from Path 2:** Internalized ATPs with `available_to_path3: true`
These become creative tools — internalized theory as songwriting vocabulary.

---

## Morning Brief — 3 Sections in Order

**Section 1 — Yesterday's Acquisitions (mirror)**
A one-line summary of what you captured or practiced the day before.
> e.g. "Added Dorian Mode card to Path 1. Practiced A minor pentatonic (Route 2), reached 80 BPM. Wrote Seed 022."

Read it. Remember what you built. Let it settle.

**Section 2 — Your Intention Today (question)**
One prompt: *"What do you want to work on today?"*
Write one sentence or leave blank. If you write something, the system routes you to the right path.

**Section 3 — Fallback Schedule (only if Section 2 is blank)**

| Path | Suggestion |
|---|---|
| Path 1 | Read next section. Run Creative Derivation on one concept. |
| Path 2 | Pre-Test any cards due today. Practice if needed. |
| Path 3 | Check Seeds folder. Any fragment ready to become a draft? |

Pick one. Your intention always overrides the schedule.

---

## Database Schemas

### Atomic Skill Card (Path 1)
```yaml
title: "Minor Pentatonic — Interval Awareness"
source_url: "https://musictheory.net/..."
source_type: SELF            # SELF | EXTERNAL
date_captured: 2026-02-21
tags: [pentatonic, minor, intervals]
my_insight: >
  The ♭3 and ♭7 are the identity tones. Once I found them as
  landmarks, the whole position reorganized around them.
review_status: new           # new | learning | mastered
atp_candidate: true
```

### Muscle Memory Vault — ATP Record (Path 2)
```yaml
atp_id: "ATP-2026-021"
created_date: "2026-02-21"
graduated_date: "2026-03-07"

concept:
  name: "Minor Pentatonic — Interval Awareness"
  route: 2                   # 1 = pure memory | 2 = theory+guitar | 3 = guitar-only
  type: scale                # scale | interval | triad | chord | technique
  source_card: "[[Minor Pentatonic — Interval Awareness]]"

session_record:
  bpm_reached: 94
  what_felt_clear: "♭3 on B string — instant now"
  what_felt_stuck: "♭7 on G string — last to click"
  my_words: >
    Called note names out loud first, then internalized to silent labeling,
    then played at tempo from feel alone.

review_history:
  - date: "2026-02-28"
    cognitive_load: high
    action: "Returned to practice — G string ♭7 isolated"
  - date: "2026-03-07"
    cognitive_load: low
    action: "Graduated — coupling confirmed"

maintenance:
  interval_days: 14
  next_review: "2026-03-21"
  degradation_flag: false

available_to_path3: true
creative_applications:
  - "Blues improvisation over Am"
  - "Melody using ♭3 as emotional anchor"
linked_seeds:
  - "[[SEED-2026-019]]"
```

### Creative Seed Vault (Path 3)
```yaml
seed_id: "SEED-2026-021"
created_date: "2026-02-21"
maturity: fragment            # fragment | draft | production_ready

raw_input:
  type: hum                   # hum | lyrics | chord_progression | rhythm_pattern | mixed
  recording_file: "seed_021.m4a"
  lyric_fragment: |
    Something about leaving but not knowing where to go

musical_dna:
  detected_key: "A minor"
  estimated_bpm: 72
  time_signature: "4/4"
  rhythm_feel: "slow, breath-like"

mood:
  primary: melancholic
  secondary: [longing, quietly_hopeful]
energy_level: 2               # 1–5
theme_keywords: [departure, uncertainty, stillness]
reference_artists: [Sufjan Stevens, Phoebe Bridgers]

arrangement_hints:
  instrumentation_feel: "sparse acoustic, maybe cello"
  what_it_needs: "an unresolved chord under the second phrase"
  what_to_avoid: "strong backbeat"

linked_theory_cards:
  - "[[Aeolian Mode — Natural Minor]]"
linked_atp_records:
  - "[[ATP-2026-021]]"

ai_sessions:
  - date: null
    prompt_sent: null
    ai_suggestion: null
    accepted: null

status: awaiting_arrangement
```

---

## Obsidian Folder Structure
```
/MusicEngine/
  00_Inbox/
  01_Skills/
    Theory/
    MuscleMemory/
      Route1_PureMemory/
      Route2_TheoryGuitar/
      Route3_GuitarOnly/
  02_Practice_Log/
  03_Projects/
    Seeds/
    Arrangements/
```

---

## Version History
- v1 — Single pipeline
- v2 — Three evolution paths introduced
- v3 — Theory-Mechanics Integration, Coupling Engine, ATP framework
- v4 — Path 2 split into 3 pre-test routes. Full system diagram combined.

---

## TODO
> [ ] Set BPM thresholds for Route 2 pre-test (Minor Pentatonic Position 1)
> [ ] Build n8n pre-test form with route selector
> [ ] Build 14-day review trigger in n8n scheduler
> [ ] First Route 3 entry: hammer-on technique from "Love of My Life" fingerpicking

## References
- Obsidian Vault: `[set local path]`
- n8n: `http://localhost:5678`
- AnkiConnect: `http://localhost:8765`
- Jina Extractor: `https://r.jina.ai/`
