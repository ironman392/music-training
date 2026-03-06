#!/usr/bin/env python3
"""
Music Learning Engine — Interactive CLI
Based on: Personal Music Learning & Evolution Engine v4
"""

import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

# ── Paths ────────────────────────────────────────────────────────────────────
BASE_DIR   = Path(__file__).parent
DATA_DIR   = BASE_DIR / "data"
ATP_FILE   = DATA_DIR / "atp_records.json"
LOG_FILE   = DATA_DIR / "session_logs.json"
SCHED_FILE = DATA_DIR / "review_schedule.json"
BRIEF_FILE = DATA_DIR / "morning_briefs.json"

# ── Helpers ──────────────────────────────────────────────────────────────────
def setup():
    DATA_DIR.mkdir(exist_ok=True)
    for f in [ATP_FILE, LOG_FILE, SCHED_FILE, BRIEF_FILE]:
        if not f.exists():
            f.write_text("[]", encoding="utf-8")

def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []

def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

def today():
    return datetime.today().strftime("%Y-%m-%d")

def ask(prompt_text, default=None):
    suffix = f" [{default}]" if default else ""
    raw = input(f"  {prompt_text}{suffix}: ").strip()
    return raw if raw else (default or "")

def yn(prompt_text):
    while True:
        r = input(f"  {prompt_text} (y/n): ").strip().lower()
        if r in ("y", "n"):
            return r == "y"

def hr(char="─", width=50):
    print(char * width)

def header(title):
    print()
    hr("═")
    print(f"  {title}")
    hr("═")

def section(title):
    print()
    hr()
    print(f"  {title}")
    hr()

# ── Morning Brief ─────────────────────────────────────────────────────────────
def morning_brief():
    header("MORNING BRIEF")

    # Section 1 — Yesterday's acquisitions
    section("Section 1 — Yesterday's Acquisitions (mirror)")
    briefs   = load(BRIEF_FILE)
    yesterday = (datetime.today() - timedelta(days=1)).strftime("%Y-%m-%d")
    past     = [b for b in briefs if b["date"] == yesterday]
    if past:
        for b in past:
            print(f"  → {b['summary']}")
    else:
        print("  (no record from yesterday — blank slate)")

    # Section 2 — Intention
    section("Section 2 — Your Intention Today")
    intention = ask("What do you want to work on today? (Enter to skip)").strip()

    if not intention:
        # Section 3 — Fallback schedule
        section("Section 3 — Fallback Schedule")
        print("  Path 1  →  Read next section. Run Creative Derivation on one concept.")
        print("  Path 2  →  Pre-Test any cards due today. Practice if needed.")
        print("  Path 3  →  Check Seeds folder. Any fragment ready to become a draft?")
        print()
        chosen = ask("Pick a path (1 / 2 / 3)", "2")
        return chosen

    print(f"\n  Intention noted: {intention}")
    # Simple keyword routing
    lower = intention.lower()
    if any(w in lower for w in ["pentatonic","scale","chord","interval","note","theory","mode","key"]):
        return "2"
    elif any(w in lower for w in ["hum","lyric","song","seed","melody","write","compose"]):
        return "3"
    else:
        return "1"

# ── Pre-Test (Path 2) ─────────────────────────────────────────────────────────
def pretest(concept_name=None):
    header("PATH 2 — PRE-TEST")

    if not concept_name:
        concept_name = ask("Concept name", "Minor Pentatonic Scale — Position 1")

    print()
    print("  Classify the route:")
    print("    1  — Pure Theory Memory     (no guitar needed, e.g. key signatures)")
    print("    2  — Theory + Guitar        (fretboard location, e.g. pentatonic shapes)")
    print("    3  — Guitar-Only Technique  (physical skill, e.g. hammer-on, bend)")
    print()
    route = ask("Route (1 / 2 / 3)", "2")

    if route == "1":
        _route1(concept_name)
    elif route == "2":
        _route2(concept_name)
    elif route == "3":
        _route3(concept_name)
    else:
        print("  Invalid route.")

def _route1(concept):
    section("Route 1 — Pure Theory Memory")
    print(f"  Concept: {concept}")
    print(f"  Q: Can you recall it correctly right now?")
    if yn("Answer"):
        _schedule(concept, route=1)
        print(f"\n  ✓ Already memorized. 14-day reminder scheduled for {_next_review()}.")
    else:
        print("\n  → Study now (flashcard / write it out). Come back when ready to retest.")
        input("  Press Enter when you've studied...")
        _route1(concept)   # retest

def _route2(concept):
    section("Route 2 — Theory + Guitar")
    print(f"  Concept: {concept}")
    print(f"  Q: Can you explain it AND play it on the guitar?")
    if yn("Answer"):
        _schedule(concept, route=2)
        print(f"\n  ✓ Both clear. 14-day reminder scheduled for {_next_review()}.")
    else:
        print("\n  → Let's start a practice session.")
        practice_session(concept, route=2)

def _route3(concept):
    section("Route 3 — Guitar-Only Technique")
    print(f"  Concept: {concept}")
    print(f"  Q: Can you do it cleanly at tempo?")
    if yn("Answer"):
        _schedule(concept, route=3)
        print(f"\n  ✓ Already clean. 14-day reminder scheduled for {_next_review()}.")
    else:
        print("\n  → Let's start a technique drill.")
        practice_session(concept, route=3)

# ── Practice Session ──────────────────────────────────────────────────────────
def practice_session(concept=None, route=None):
    header("PRACTICE SESSION RECORD")

    if not concept:
        concept = ask("Concept name", "Minor Pentatonic Scale — Position 1")
    if not route:
        route = int(ask("Route (1 / 2 / 3)", "2"))

    print(f"\n  Concept : {concept}")
    print(f"  Route   : {route}")
    print()
    print("  Go practice now. Return here when the session is done.")
    print()
    input("  Press Enter when you're ready to log the session ...")

    section("Log your session")
    bpm         = ask("BPM reached (or press Enter for N/A)", "N/A")
    felt_clear  = ask("What felt clear?")
    felt_stuck  = ask("What felt stuck?")
    my_words    = ask("Your own words — what did you discover?")

    t = today()

    # ── Session log
    logs       = load(LOG_FILE)
    session_id = f"SESSION-{t}-{len(logs)+1:03d}"
    log_entry  = {
        "session_id"     : session_id,
        "date"           : t,
        "concept"        : concept,
        "route"          : route,
        "bpm_reached"    : bpm,
        "what_felt_clear": felt_clear,
        "what_felt_stuck": felt_stuck,
        "my_words"       : my_words,
    }
    logs.append(log_entry)
    save(LOG_FILE, logs)

    # ── ATP record
    atps   = load(ATP_FILE)
    atp_id = f"ATP-{t}-{len(atps)+1:03d}"
    concept_type = (
        "scale"     if any(w in concept.lower() for w in ["pentatonic","scale","mode"]) else
        "chord"     if any(w in concept.lower() for w in ["chord","triad"]) else
        "interval"  if "interval" in concept.lower() else
        "technique"
    )
    next_rev = _next_review()
    atp = {
        "atp_id"        : atp_id,
        "created_date"  : t,
        "graduated_date": None,
        "concept": {
            "name"       : concept,
            "route"      : route,
            "type"       : concept_type,
        },
        "session_record": {
            "bpm_reached"    : bpm,
            "what_felt_clear": felt_clear,
            "what_felt_stuck": felt_stuck,
            "my_words"       : my_words,
        },
        "review_history" : [],
        "maintenance": {
            "interval_days"   : 14,
            "next_review"     : next_rev,
            "degradation_flag": False,
        },
        "available_to_path3": False,
    }
    atps.append(atp)
    save(ATP_FILE, atps)

    # ── Morning brief summary
    briefs = load(BRIEF_FILE)
    snippet = my_words[:60] + ("..." if len(my_words) > 60 else "")
    briefs.append({
        "date"   : t,
        "summary": f"Practiced {concept} (Route {route}) — BPM: {bpm}. {snippet}",
    })
    save(BRIEF_FILE, briefs)

    # ── Schedule 14-day review
    _schedule(concept, route=route, atp_id=atp_id)

    section("Session saved")
    print(f"  Session ID     : {session_id}")
    print(f"  ATP record     : {atp_id}")
    print(f"  Next 14-day review : {next_rev}")
    print()
    print("  Good work. That session is in the Muscle Memory Vault.")

# ── 14-Day Review ─────────────────────────────────────────────────────────────
def check_reviews():
    header("14-DAY REVIEWS")

    schedule = load(SCHED_FILE)
    t        = today()
    due      = [s for s in schedule if s["review_date"] <= t and not s["done"]]

    if not due:
        print("\n  No reviews due today. Come back later.")
        return

    print(f"\n  {len(due)} review(s) due today.\n")

    for item in due:
        hr()
        print(f"  Concept : {item['concept']}  (Route {item['route']})")
        print()

        if item["route"] == 1:
            q = "Can you recall it correctly right now?"
        elif item["route"] == 2:
            q = "Can you explain it AND play it on the guitar?"
        else:
            q = "Can you do it cleanly at tempo?"

        print(f"  Q: {q}")
        easy = yn("Is it easy now? (low cognitive load)")

        if easy:
            print()
            print("  ✓ Graduated! → Concept moves to Muscle Memory Vault.")
            print("    It is now available as a creative tool for Path 3.")
            _graduate_atp(item.get("atp_id"), t)
        else:
            print("\n  → Returning to practice. Another 14-day cycle starts after.")
            practice_session(item["concept"], item["route"])
            _update_atp_history(item.get("atp_id"), t, "high", "Returned to practice")

        item["done"] = True

    save(SCHED_FILE, schedule)
    print()
    print("  All reviews processed for today.")

# ── ATP Helpers ───────────────────────────────────────────────────────────────
def _graduate_atp(atp_id, date):
    if not atp_id:
        return
    atps = load(ATP_FILE)
    for a in atps:
        if a["atp_id"] == atp_id:
            a["graduated_date"]    = date
            a["available_to_path3"] = True
            a["review_history"].append({
                "date"          : date,
                "cognitive_load": "low",
                "action"        : "Graduated — internalized. Available to Path 3.",
            })
    save(ATP_FILE, atps)

def _update_atp_history(atp_id, date, load_level, action):
    if not atp_id:
        return
    atps = load(ATP_FILE)
    for a in atps:
        if a["atp_id"] == atp_id:
            a["review_history"].append({
                "date"          : date,
                "cognitive_load": load_level,
                "action"        : action,
            })
    save(ATP_FILE, atps)

def _schedule(concept, route, atp_id=None):
    schedule = load(SCHED_FILE)
    schedule.append({
        "concept"    : concept,
        "route"      : route,
        "atp_id"     : atp_id,
        "review_date": _next_review(),
        "done"       : False,
    })
    save(SCHED_FILE, schedule)

def _next_review():
    return (datetime.today() + timedelta(days=14)).strftime("%Y-%m-%d")

# ── Dashboard ────────────────────────────────────────────────────────────────
def dashboard():
    header("DASHBOARD")

    atps     = load(ATP_FILE)
    logs     = load(LOG_FILE)
    schedule = load(SCHED_FILE)
    t        = today()

    due_count  = len([s for s in schedule if s["review_date"] <= t and not s["done"]])
    graduated  = [a for a in atps if a.get("graduated_date")]
    in_prog    = [a for a in atps if not a.get("graduated_date")]

    print(f"\n  ATP records total   : {len(atps)}")
    print(f"  Graduated (Path 3)  : {len(graduated)}")
    print(f"  In progress         : {len(in_prog)}")
    print(f"  Reviews due today   : {due_count}")
    print(f"  Total sessions logged: {len(logs)}")

    if logs:
        last = logs[-1]
        print(f"\n  Last session  : {last['date']}")
        print(f"  Concept       : {last['concept']}")
        print(f"  BPM reached   : {last['bpm_reached']}")
        print(f"  Felt clear    : {last['what_felt_clear']}")
        print(f"  Felt stuck    : {last['what_felt_stuck']}")

    upcoming = sorted(
        [s for s in schedule if not s["done"]],
        key=lambda x: x["review_date"]
    )[:5]
    if upcoming:
        print("\n  Upcoming reviews:")
        for u in upcoming:
            print(f"    {u['review_date']}  —  {u['concept']}")

    if graduated:
        print("\n  Creative tools available to Path 3:")
        for a in graduated[-5:]:
            print(f"    ✓ {a['concept']['name']}")

# ── Quick log (no pre-test, just record gains) ────────────────────────────────
def quick_log():
    """Fastest path: just log what you practiced right now."""
    header("QUICK GAINS LOG")
    print("  Use this when you're mid-practice and want to record a gain fast.\n")

    concept     = ask("What were you just practicing?", "Minor Pentatonic — Position 1")
    bpm         = ask("BPM reached (or N/A)", "N/A")
    gain        = ask("What clicked / what improved?")
    next_focus  = ask("What to focus on next time? (or Enter to skip)")

    t      = today()
    logs   = load(LOG_FILE)
    log_id = f"QUICKLOG-{t}-{len(logs)+1:03d}"

    logs.append({
        "session_id"     : log_id,
        "date"           : t,
        "concept"        : concept,
        "route"          : "quick",
        "bpm_reached"    : bpm,
        "what_felt_clear": gain,
        "what_felt_stuck": next_focus,
        "my_words"       : gain,
    })
    save(LOG_FILE, logs)

    briefs = load(BRIEF_FILE)
    briefs.append({
        "date"   : t,
        "summary": f"Quick log — {concept} — BPM: {bpm}. Gain: {gain}" + (f" | Next: {next_focus}" if next_focus else ""),
    })
    save(BRIEF_FILE, briefs)

    print(f"\n  ✓ Saved as {log_id}")
    if next_focus:
        print(f"  Next session focus : {next_focus}")

# ── Main Menu ────────────────────────────────────────────────────────────────
MENU = """
  1  —  Morning Brief
  2  —  Pre-Test a concept        (Path 2 — choose route)
  3  —  Log a full practice session
  4  —  Quick gains log           (fastest option mid-practice)
  5  —  Check 14-day reviews
  6  —  Dashboard
  q  —  Quit
"""

def main():
    setup()

    print()
    print("╔══════════════════════════════════════════════╗")
    print("║   Music Learning Engine  v4                  ║")
    print("║   Path 2 active — Theory-Mechanics Bridge    ║")
    print("╚══════════════════════════════════════════════╝")

    # Auto-show due reviews on startup
    schedule = load(SCHED_FILE)
    t        = today()
    due      = [s for s in schedule if s["review_date"] <= t and not s["done"]]
    if due:
        print(f"\n  ⚑  {len(due)} review(s) due today  (option 5)")

    while True:
        print(MENU)
        choice = ask("Choice").lower()

        if choice == "1":
            path = morning_brief()
            if yn(f"\n  Route to Path {path}?"):
                if path == "2":
                    pretest()
                elif path == "1":
                    print("  → Open your theory notes or musictheory.net and start Path 1.")
                elif path == "3":
                    print("  → Open your Seeds folder. Check what fragments are ready.")

        elif choice == "2":
            pretest()

        elif choice == "3":
            practice_session()

        elif choice == "4":
            quick_log()

        elif choice == "5":
            check_reviews()

        elif choice == "6":
            dashboard()

        elif choice == "q":
            print("\n  Good practice. See you tomorrow.\n")
            sys.exit(0)

        else:
            print("  Invalid choice — try again.")

if __name__ == "__main__":
    main()
