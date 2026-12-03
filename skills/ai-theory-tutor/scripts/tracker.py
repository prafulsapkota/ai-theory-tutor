#!/usr/bin/env python3
"""
AI Theory Tutor — Curriculum & Mastery Progress Tracker.
Zero external dependencies (Python 3 stdlib only).

Automatically bootstraps persistent user state on first run into:
  $AI_THEORY_TUTOR_HOME  (if set)
  ~/.ai-theory-tutor/    (default, shared across all agent harnesses)
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SKILL_ROOT = Path(__file__).resolve().parent.parent
SEED_CURRICULUM = SKILL_ROOT / "assets" / "curriculum.default.json"
DEFAULT_STATE_DIR = Path(
    os.environ.get("AI_THEORY_TUTOR_HOME", str(Path.home() / ".ai-theory-tutor"))
).expanduser()

VALID_STATUSES = (
    "not_started",
    "learning",
    "testing",
    "relearning",
    "retesting",
    "mastered",
)

LEVEL_LABELS = {
    0: "Not Started",
    1: "Exposed",
    2: "Developing",
    3: "Partial Mastery",
    4: "Near Mastery",
    5: "Mastered",
}

STATUS_ICONS = {
    "not_started": "[ ]",
    "learning": "[L]",
    "testing": "[T]",
    "relearning": "[R]",
    "retesting": "[X]",
    "mastered": "[✓]",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def iter_subtopics(curriculum: dict[str, Any]):
    for mod in curriculum.get("modules", []):
        for topic in mod.get("topics", []):
            for sub in topic.get("subtopics", []):
                yield mod, topic, sub


def find_subtopic(curriculum: dict[str, Any], subtopic_id: str):
    for mod, topic, sub in iter_subtopics(curriculum):
        if sub["id"] == subtopic_id:
            return mod, topic, sub
    return None, None, None


def get_subtopic_state(progress: dict[str, Any], subtopic_id: str) -> dict[str, Any]:
    state = progress.setdefault("subtopics", {}).get(subtopic_id)
    if state is None:
        return {
            "status": "not_started",
            "mastery_level": 0,
            "mastered_concepts": [],
            "weak_areas": [],
            "exam_attempts": [],
            "notes": "",
            "last_updated": None,
        }
    return state


def ensure_subtopic_state(progress: dict[str, Any], subtopic_id: str) -> dict[str, Any]:
    subtopics = progress.setdefault("subtopics", {})
    if subtopic_id not in subtopics:
        subtopics[subtopic_id] = {
            "status": "not_started",
            "mastery_level": 0,
            "mastered_concepts": [],
            "weak_areas": [],
            "exam_attempts": [],
            "notes": "",
            "last_updated": None,
        }
    return subtopics[subtopic_id]


def dedup_append(items: list[str], additions: list[str]) -> list[str]:
    existing_lower = {x.strip().lower() for x in items}
    for item in additions:
        cleaned = item.strip()
        if cleaned and cleaned.lower() not in existing_lower:
            items.append(cleaned)
            existing_lower.add(cleaned.lower())
    return items


def remove_case_insensitive(items: list[str], removals: list[str]) -> list[str]:
    remove_lower = {x.strip().lower() for x in removals if x.strip()}
    return [x for x in items if x.strip().lower() not in remove_lower]


def find_next_unmastered(curriculum: dict[str, Any], progress: dict[str, Any], after_id: str | None = None):
    ordered = list(iter_subtopics(curriculum))
    if not ordered:
        return None, None, None

    start_idx = 0
    if after_id:
        for idx, (_, _, sub) in enumerate(ordered):
            if sub["id"] == after_id:
                start_idx = idx + 1
                break

    for mod, topic, sub in ordered[start_idx:] + ordered[:start_idx]:
        st = get_subtopic_state(progress, sub["id"])
        if st["status"] != "mastered":
            return mod, topic, sub
    return None, None, None


def progress_bar(done: int, total: int, width: int = 16) -> str:
    if total <= 0:
        return "[" + "-" * width + "] 0%"
    pct = done / total
    filled = round(pct * width)
    return "[" + "#" * filled + "-" * (width - filled) + f"] {pct * 100:5.1f}%"


def render_markdown_files(curriculum: dict[str, Any], progress: dict[str, Any], data_dir: Path) -> None:
    all_subs = list(iter_subtopics(curriculum))
    total = len(all_subs)
    mastered_count = sum(
        1 for _, _, s in all_subs if get_subtopic_state(progress, s["id"])["status"] == "mastered"
    )
    in_progress_count = sum(
        1
        for _, _, s in all_subs
        if get_subtopic_state(progress, s["id"])["status"] not in ("not_started", "mastered")
    )

    lines: list[str] = [
        "# AI Systems Theory — Learning Progress",
        "",
        f"- **Updated:** `{utc_now()}`",
        f"- **Overall Mastery:** `{mastered_count}/{total}` subtopics mastered (`{progress_bar(mastered_count, total)}`)",
        f"- **In Progress:** `{in_progress_count}`",
        f"- **Active Subtopic:** `{progress.get('active_subtopic_id') or 'None'}`",
        "",
        "## Submodule Summary",
        "",
        "| Submodule | Mastered | Progress |",
        "| :--- | :---: | :--- |",
    ]

    for mod in curriculum.get("modules", []):
        m_subs = [s for t in mod.get("topics", []) for s in t.get("subtopics", [])]
        m_done = sum(
            1 for s in m_subs if get_subtopic_state(progress, s["id"])["status"] == "mastered"
        )
        lines.append(
            f"| {mod['title']} (`{mod['id']}`) | {m_done}/{len(m_subs)} | `{progress_bar(m_done, len(m_subs), 12)}` |"
        )

    weak_entries = []
    for mod, topic, sub in all_subs:
        st = get_subtopic_state(progress, sub["id"])
        if st["weak_areas"]:
            weak_entries.append((mod, topic, sub, st))

    lines.extend(["", "## Open Knowledge Gaps (`weak_areas`)", ""])
    if not weak_entries:
        lines.append("_No open knowledge gaps recorded._")
    else:
        for mod, topic, sub, st in weak_entries:
            lines.append(
                f"- **{mod['title']} → {topic['title']} → {sub['title']}** (`{sub['id']}`, phase: `{st['status']}`, level: `{st['mastery_level']}/5`)"
            )
            for w in st["weak_areas"]:
                lines.append(f"  - {w}")

    lines.extend(["", "## Detailed Subtopic Tracker", ""])
    for mod in curriculum.get("modules", []):
        lines.append(f"### {mod['title']} (`{mod['id']}`)")
        for topic in mod.get("topics", []):
            lines.append(f"- **{topic['title']}** (`{topic['id']}`)")
            for sub in topic.get("subtopics", []):
                st = get_subtopic_state(progress, sub["id"])
                icon = STATUS_ICONS.get(st["status"], "[?]")
                lvl = st["mastery_level"]
                lbl = LEVEL_LABELS.get(lvl, str(lvl))
                tag = " *(custom)*" if sub.get("custom") else ""
                lines.append(
                    f"  - `{icon}` **{sub['title']}** (`{sub['id']}`){tag} — `{st['status']}` · Level `{lvl}/5` ({lbl})"
                )
        lines.append("")

    history = progress.get("history", [])[-15:]
    lines.extend(["## Recent Session History", ""])
    if not history:
        lines.append("_No sessions recorded yet._")
    else:
        for entry in reversed(history):
            lines.append(
                f"- `{entry.get('timestamp', '')}` — **{entry.get('event', '')}** `{entry.get('subtopic_id', '')}`: {entry.get('detail', '')}"
            )

    (data_dir / "PROGRESS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Render user's live CURRICULUM.md (includes any custom modules/topics/subtopics)
    ov: list[str] = [
        f"# {curriculum.get('title', 'AI Systems Theory Curriculum')}",
        "",
        f"- **Source:** {curriculum.get('source', 'Custom')}",
        f"- **Mode:** Theory-Only (`{curriculum.get('mode', 'theory_only')}`)",
        f"- **Submodules:** {len(curriculum.get('modules', []))} | **Subtopics:** {total}",
        "",
    ]
    for idx, mod in enumerate(curriculum.get("modules", []), start=1):
        m_subs = [s for t in mod.get("topics", []) for s in t.get("subtopics", [])]
        ov.append(f"## {idx}. {mod['title']} (`{mod['id']}`) — {len(m_subs)} subtopics")
        if mod.get("description"):
            ov.append(f"_{mod['description']}_")
        ov.append("")
        for topic in mod.get("topics", []):
            ov.append(f"### {topic['title']} (`{topic['id']}`)")
            for sub in topic.get("subtopics", []):
                custom_tag = " `[custom]`" if sub.get("custom") else ""
                ov.append(f"- **{sub['title']}** (`{sub['id']}`){custom_tag}")
                if sub.get("theory_focus"):
                    ov.append(f"  - *Theory focus:* {sub['theory_focus']}")
            ov.append("")
    (data_dir / "CURRICULUM.md").write_text("\n".join(ov) + "\n", encoding="utf-8")


def ensure_initialized(data_dir: Path, quiet: bool = False) -> tuple[dict[str, Any], dict[str, Any], bool]:
    """Automatically creates user state directory and seed files on first run."""
    created_any = False
    data_dir.mkdir(parents=True, exist_ok=True)
    curriculum_path = data_dir / "curriculum.json"
    progress_path = data_dir / "progress.json"

    if not curriculum_path.exists():
        if not SEED_CURRICULUM.exists():
            print(f"Error: bundled seed curriculum missing at {SEED_CURRICULUM}", file=sys.stderr)
            sys.exit(1)
        shutil.copyfile(SEED_CURRICULUM, curriculum_path)
        created_any = True

    if not progress_path.exists():
        save_json(progress_path, {
            "schema_version": "1.0",
            "initialized_at": utc_now(),
            "active_subtopic_id": None,
            "subtopics": {},
            "history": [],
        })
        created_any = True

    curriculum = load_json(curriculum_path)
    progress = load_json(progress_path)

    if created_any or not (data_dir / "PROGRESS.md").exists():
        render_markdown_files(curriculum, progress, data_dir)
        if created_any and not quiet:
            print(f"[first-run] Initialized AI Theory Tutor state at {data_dir}", file=sys.stderr)

    return curriculum, progress, created_any


def cmd_init(args, curriculum, progress, data_dir, created_any):
    print(f"State Directory: {data_dir}")
    print(f"Curriculum JSON: {data_dir / 'curriculum.json'}")
    print(f"Progress JSON:   {data_dir / 'progress.json'}")
    print(f"Progress Report: {data_dir / 'PROGRESS.md'}")
    print(f"Curriculum Doc:  {data_dir / 'CURRICULUM.md'}")
    print(f"Status:          {'Initialized on this run' if created_any else 'Already initialized (preserved existing state)'}")


def cmd_status(args, curriculum, progress, data_dir, created_any):
    all_subs = list(iter_subtopics(curriculum))
    total = len(all_subs)
    mastered = sum(
        1 for _, _, s in all_subs if get_subtopic_state(progress, s["id"])["status"] == "mastered"
    )
    print(f"Curriculum: {curriculum.get('title')}")
    print(f"State Dir:  {data_dir}")
    print(f"Overall:    {mastered}/{total} subtopics mastered {progress_bar(mastered, total)}")
    print("")
    for mod in curriculum.get("modules", []):
        m_subs = [s for t in mod.get("topics", []) for s in t.get("subtopics", [])]
        m_done = sum(
            1 for s in m_subs if get_subtopic_state(progress, s["id"])["status"] == "mastered"
        )
        print(f"  {mod['title']:<26} {m_done:>2}/{len(m_subs):<2} {progress_bar(m_done, len(m_subs), 12)}")

    active_id = progress.get("active_subtopic_id")
    print("")
    if active_id:
        mod, topic, sub = find_subtopic(curriculum, active_id)
        if sub:
            st = get_subtopic_state(progress, active_id)
            print(f"Active Subtopic: {mod['title']} -> {topic['title']} -> {sub['title']}")
            print(f"  ID:            {sub['id']}")
            print(f"  Phase:         {st['status']} | Mastery: {st['mastery_level']}/5 ({LEVEL_LABELS.get(st['mastery_level'], '')})")
            print(f"  Theory Focus:  {sub.get('theory_focus', '')}")
            if st["weak_areas"]:
                print("  Weak Areas:")
                for w in st["weak_areas"]:
                    print(f"    - {w}")
            if st["mastered_concepts"]:
                print(f"  Mastered Concepts ({len(st['mastered_concepts'])}): {', '.join(st['mastered_concepts'])}")
        else:
            print(f"Active Subtopic ID '{active_id}' not found in curriculum.")
    else:
        mod, topic, sub = find_next_unmastered(curriculum, progress)
        if sub:
            print("Active Subtopic: None")
            print(f"Suggested Next:  {mod['title']} -> {topic['title']} -> {sub['title']} ({sub['id']})")
        else:
            print("All subtopics in the curriculum are mastered!")


def cmd_next(args, curriculum, progress, data_dir, created_any):
    active_id = progress.get("active_subtopic_id")
    if active_id:
        mod, topic, sub = find_subtopic(curriculum, active_id)
        if sub and get_subtopic_state(progress, active_id)["status"] != "mastered":
            st = get_subtopic_state(progress, active_id)
            print(json.dumps({
                "mode": "resume_active",
                "first_run": created_any,
                "state_dir": str(data_dir),
                "module": mod["title"],
                "topic": topic["title"],
                "subtopic_id": sub["id"],
                "title": sub["title"],
                "theory_focus": sub.get("theory_focus", ""),
                "state": st,
            }, indent=2))
            return

    mod, topic, sub = find_next_unmastered(curriculum, progress, after_id=active_id)
    if not sub:
        print(json.dumps({"mode": "completed_all", "state_dir": str(data_dir), "message": "Every subtopic is mastered!"}, indent=2))
        return

    st = get_subtopic_state(progress, sub["id"])
    print(json.dumps({
        "mode": "next_unmastered",
        "first_run": created_any,
        "state_dir": str(data_dir),
        "module": mod["title"],
        "topic": topic["title"],
        "subtopic_id": sub["id"],
        "title": sub["title"],
        "theory_focus": sub.get("theory_focus", ""),
        "state": st,
    }, indent=2))


def cmd_list(args, curriculum, progress, data_dir, created_any):
    for mod in curriculum.get("modules", []):
        if args.module and mod["id"] != args.module:
            continue
        mod_lines = []
        for topic in mod.get("topics", []):
            topic_lines = []
            for sub in topic.get("subtopics", []):
                st = get_subtopic_state(progress, sub["id"])
                if args.status and st["status"] != args.status:
                    continue
                icon = STATUS_ICONS.get(st["status"], "[?]")
                weak_note = f" | weak={len(st['weak_areas'])}" if st["weak_areas"] else ""
                topic_lines.append(
                    f"      {icon} {sub['id']} — {sub['title']} ({st['status']}, {st['mastery_level']}/5{weak_note})"
                )
            if topic_lines:
                mod_lines.append(f"    Topic: {topic['title']} ({topic['id']})")
                mod_lines.extend(topic_lines)
        if mod_lines:
            print(f"Module: {mod['title']} ({mod['id']})")
            for line in mod_lines:
                print(line)


def cmd_show(args, curriculum, progress, data_dir, created_any):
    mod, topic, sub = find_subtopic(curriculum, args.subtopic_id)
    if not sub:
        print(f"Error: subtopic '{args.subtopic_id}' not found.", file=sys.stderr)
        sys.exit(1)
    st = get_subtopic_state(progress, sub["id"])
    print(json.dumps({
        "module": {"id": mod["id"], "title": mod["title"]},
        "topic": {"id": topic["id"], "title": topic["title"]},
        "subtopic": sub,
        "state": st,
    }, indent=2))


def cmd_start(args, curriculum, progress, data_dir, created_any):
    mod, topic, sub = find_subtopic(curriculum, args.subtopic_id)
    if not sub:
        print(f"Error: subtopic '{args.subtopic_id}' not found.", file=sys.stderr)
        sys.exit(1)
    st = ensure_subtopic_state(progress, sub["id"])
    if st["status"] == "not_started":
        st["status"] = "learning"
        st["mastery_level"] = max(st["mastery_level"], 1)
    st["last_updated"] = utc_now()
    progress["active_subtopic_id"] = sub["id"]
    progress.setdefault("history", []).append({
        "timestamp": utc_now(),
        "event": "start",
        "subtopic_id": sub["id"],
        "detail": f"Active session started ({st['status']}, level {st['mastery_level']}/5).",
    })
    save_json(data_dir / "progress.json", progress)
    render_markdown_files(curriculum, progress, data_dir)
    print(f"Started: {mod['title']} -> {topic['title']} -> {sub['title']} ({sub['id']})")
    print(f"Phase:   {st['status']} | Mastery: {st['mastery_level']}/5")
    print(f"Focus:   {sub.get('theory_focus', '')}")


def cmd_update(args, curriculum, progress, data_dir, created_any):
    mod, topic, sub = find_subtopic(curriculum, args.subtopic_id)
    if not sub:
        print(f"Error: subtopic '{args.subtopic_id}' not found.", file=sys.stderr)
        sys.exit(1)
    st = ensure_subtopic_state(progress, sub["id"])

    if args.status:
        if args.status not in VALID_STATUSES:
            print(f"Error: invalid status '{args.status}'. Choose from {VALID_STATUSES}.", file=sys.stderr)
            sys.exit(1)
        if args.status == "mastered" and st["weak_areas"] and not args.clear_all_weak:
            remaining = remove_case_insensitive(st["weak_areas"], args.clear_weak or [])
            if remaining:
                print("Error: cannot set status=mastered while weak_areas remain. Clear them first or use log-exam/complete.", file=sys.stderr)
                sys.exit(1)
        st["status"] = args.status

    if args.level is not None:
        if not (0 <= args.level <= 5):
            print("Error: --level must be between 0 and 5.", file=sys.stderr)
            sys.exit(1)
        st["mastery_level"] = args.level

    if args.add_mastered:
        dedup_append(st["mastered_concepts"], args.add_mastered)
        st["weak_areas"] = remove_case_insensitive(st["weak_areas"], args.add_mastered)

    if args.clear_all_weak:
        st["weak_areas"] = []
    elif args.clear_weak:
        st["weak_areas"] = remove_case_insensitive(st["weak_areas"], args.clear_weak)

    if args.add_weak:
        dedup_append(st["weak_areas"], args.add_weak)

    if args.note is not None:
        st["notes"] = args.note

    st["last_updated"] = utc_now()
    progress["active_subtopic_id"] = sub["id"]
    progress.setdefault("history", []).append({
        "timestamp": utc_now(),
        "event": "update",
        "subtopic_id": sub["id"],
        "detail": f"status={st['status']}, level={st['mastery_level']}/5, weak_areas={len(st['weak_areas'])}",
    })
    save_json(data_dir / "progress.json", progress)
    render_markdown_files(curriculum, progress, data_dir)
    print(f"Updated {sub['id']}: status={st['status']}, level={st['mastery_level']}/5, weak_areas={st['weak_areas']}")


def cmd_log_exam(args, curriculum, progress, data_dir, created_any):
    mod, topic, sub = find_subtopic(curriculum, args.subtopic_id)
    if not sub:
        print(f"Error: subtopic '{args.subtopic_id}' not found.", file=sys.stderr)
        sys.exit(1)
    if not (0 <= args.score <= 100):
        print("Error: --score must be between 0 and 100.", file=sys.stderr)
        sys.exit(1)
    if not (0 <= args.level <= 5):
        print("Error: --level must be between 0 and 5.", file=sys.stderr)
        sys.exit(1)

    st = ensure_subtopic_state(progress, sub["id"])
    mastered_in = args.mastered or []
    weak_in = args.weak or []
    resolved_in = args.resolved_weak or []

    dedup_append(st["mastered_concepts"], mastered_in)
    st["weak_areas"] = remove_case_insensitive(st["weak_areas"], mastered_in + resolved_in)
    dedup_append(st["weak_areas"], weak_in)

    attempt = {
        "timestamp": utc_now(),
        "type": "reexam" if args.reexam else "exam",
        "score": args.score,
        "mastery_level": args.level,
        "mastered": mastered_in,
        "weak": weak_in,
        "summary": args.summary or "",
    }
    st["exam_attempts"].append(attempt)
    st["mastery_level"] = args.level
    st["last_updated"] = utc_now()

    if args.level == 5 and len(st["weak_areas"]) == 0:
        st["status"] = "mastered"
        next_mod, next_topic, next_sub = find_next_unmastered(curriculum, progress, after_id=sub["id"])
        progress["active_subtopic_id"] = next_sub["id"] if next_sub else None
        outcome = "MASTERED"
    else:
        st["status"] = "relearning"
        progress["active_subtopic_id"] = sub["id"]
        outcome = "RELEARNING_REQUIRED"

    progress.setdefault("history", []).append({
        "timestamp": utc_now(),
        "event": attempt["type"],
        "subtopic_id": sub["id"],
        "detail": f"score={args.score}%, level={args.level}/5 -> {st['status']} (open weak_areas={len(st['weak_areas'])})",
    })
    save_json(data_dir / "progress.json", progress)
    render_markdown_files(curriculum, progress, data_dir)

    print(f"Exam logged for {sub['id']} ({attempt['type']}): score={args.score}%, level={args.level}/5 -> {outcome}")
    if st["weak_areas"]:
        print(f"Open weak areas to reteach: {st['weak_areas']}")
    else:
        print(f"Next active subtopic: {progress.get('active_subtopic_id')}")


def cmd_complete(args, curriculum, progress, data_dir, created_any):
    mod, topic, sub = find_subtopic(curriculum, args.subtopic_id)
    if not sub:
        print(f"Error: subtopic '{args.subtopic_id}' not found.", file=sys.stderr)
        sys.exit(1)
    st = ensure_subtopic_state(progress, sub["id"])
    if st["weak_areas"] and not args.force:
        print(
            f"Blocked: cannot mark '{sub['id']}' mastered while {len(st['weak_areas'])} weak area(s) remain: {st['weak_areas']}",
            file=sys.stderr,
        )
        print("Reteach and re-exam those gaps first (or pass --force only if explicitly instructed).", file=sys.stderr)
        sys.exit(1)

    st["weak_areas"] = []
    st["status"] = "mastered"
    st["mastery_level"] = 5
    if args.summary:
        st["notes"] = args.summary
    st["last_updated"] = utc_now()

    next_mod, next_topic, next_sub = find_next_unmastered(curriculum, progress, after_id=sub["id"])
    progress["active_subtopic_id"] = next_sub["id"] if next_sub else None
    progress.setdefault("history", []).append({
        "timestamp": utc_now(),
        "event": "complete",
        "subtopic_id": sub["id"],
        "detail": args.summary or "Subtopic marked mastered (5/5).",
    })
    save_json(data_dir / "progress.json", progress)
    render_markdown_files(curriculum, progress, data_dir)
    print(f"Mastered: {sub['id']} ({sub['title']})")
    if next_sub:
        print(f"Next up:  {next_mod['title']} -> {next_topic['title']} -> {next_sub['title']} ({next_sub['id']})")
    else:
        print("Congratulations! All curriculum subtopics are mastered.")


def cmd_add_module(args, curriculum, progress, data_dir, created_any):
    if any(m["id"] == args.id for m in curriculum.get("modules", [])):
        print(f"Error: module '{args.id}' already exists.", file=sys.stderr)
        sys.exit(1)
    curriculum.setdefault("modules", []).append({
        "id": args.id,
        "title": args.title,
        "description": args.description or "",
        "custom": True,
        "topics": [],
    })
    save_json(data_dir / "curriculum.json", curriculum)
    render_markdown_files(curriculum, progress, data_dir)
    print(f"Added module: {args.title} ({args.id})")


def cmd_add_topic(args, curriculum, progress, data_dir, created_any):
    mod = next((m for m in curriculum.get("modules", []) if m["id"] == args.module), None)
    if not mod:
        print(f"Error: module '{args.module}' not found.", file=sys.stderr)
        sys.exit(1)
    full_id = args.id if "." in args.id else f"{mod['id']}.{args.id}"
    if any(t["id"] == full_id for t in mod.get("topics", [])):
        print(f"Error: topic '{full_id}' already exists.", file=sys.stderr)
        sys.exit(1)
    mod.setdefault("topics", []).append({
        "id": full_id,
        "title": args.title,
        "custom": True,
        "subtopics": [],
    })
    save_json(data_dir / "curriculum.json", curriculum)
    render_markdown_files(curriculum, progress, data_dir)
    print(f"Added topic: {args.title} ({full_id}) under module '{mod['id']}'")


def cmd_add_subtopic(args, curriculum, progress, data_dir, created_any):
    target_topic = None
    for mod in curriculum.get("modules", []):
        for topic in mod.get("topics", []):
            if topic["id"] == args.topic:
                target_topic = topic
                break
        if target_topic:
            break
    if not target_topic:
        print(f"Error: topic '{args.topic}' not found.", file=sys.stderr)
        sys.exit(1)

    full_id = args.id if "." in args.id else f"{target_topic['id']}.{args.id}"
    _, _, existing = find_subtopic(curriculum, full_id)
    if existing:
        print(f"Error: subtopic '{full_id}' already exists.", file=sys.stderr)
        sys.exit(1)

    target_topic.setdefault("subtopics", []).append({
        "id": full_id,
        "title": args.title,
        "source_question_count": args.weight,
        "theory_focus": args.theory_focus or f"Core conceptual foundations, mechanics, trade-offs, and failure modes of {args.title}.",
        "custom": True,
    })
    save_json(data_dir / "curriculum.json", curriculum)
    render_markdown_files(curriculum, progress, data_dir)
    print(f"Added subtopic: {args.title} ({full_id}) under topic '{target_topic['id']}'")


def cmd_render(args, curriculum, progress, data_dir, created_any):
    render_markdown_files(curriculum, progress, data_dir)
    print(f"Rendered {data_dir / 'PROGRESS.md'} and {data_dir / 'CURRICULUM.md'}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="AI Theory Tutor curriculum and mastery tracker.")
    p.add_argument(
        "--data-dir",
        type=Path,
        default=DEFAULT_STATE_DIR,
        help="Override state directory (default: $AI_THEORY_TUTOR_HOME or ~/.ai-theory-tutor).",
    )
    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="Initialize (or verify) ~/.ai-theory-tutor state directory.")
    sub.add_parser("status", help="Show overall mastery and active subtopic.")
    sub.add_parser("next", help="Show current unfinished or next unmastered subtopic as JSON.")

    p_list = sub.add_parser("list", help="List curriculum subtopics and mastery states.")
    p_list.add_argument("--module", help="Filter by module ID.")
    p_list.add_argument("--status", choices=VALID_STATUSES, help="Filter by status.")

    p_show = sub.add_parser("show", help="Show full details for a subtopic.")
    p_show.add_argument("subtopic_id")

    p_start = sub.add_parser("start", help="Start or resume a subtopic.")
    p_start.add_argument("subtopic_id")

    p_upd = sub.add_parser("update", help="Update subtopic phase, level, concepts, or weak areas.")
    p_upd.add_argument("subtopic_id")
    p_upd.add_argument("--status", choices=VALID_STATUSES)
    p_upd.add_argument("--level", type=int)
    p_upd.add_argument("--add-mastered", action="append", default=[])
    p_upd.add_argument("--add-weak", action="append", default=[])
    p_upd.add_argument("--clear-weak", action="append", default=[])
    p_upd.add_argument("--clear-all-weak", action="store_true")
    p_upd.add_argument("--note")

    p_exam = sub.add_parser("log-exam", help="Log an exam or re-exam attempt and transition state.")
    p_exam.add_argument("subtopic_id")
    p_exam.add_argument("--score", type=int, required=True)
    p_exam.add_argument("--level", type=int, required=True)
    p_exam.add_argument("--mastered", action="append", default=[])
    p_exam.add_argument("--weak", action="append", default=[])
    p_exam.add_argument("--resolved-weak", action="append", default=[])
    p_exam.add_argument("--summary", default="")
    p_exam.add_argument("--reexam", action="store_true")

    p_comp = sub.add_parser("complete", help="Mark a subtopic mastered (blocked if weak_areas remain).")
    p_comp.add_argument("subtopic_id")
    p_comp.add_argument("--summary", default="")
    p_comp.add_argument("--force", action="store_true")

    p_am = sub.add_parser("add-module", help="Add a new submodule to curriculum.json.")
    p_am.add_argument("--id", required=True)
    p_am.add_argument("--title", required=True)
    p_am.add_argument("--description", default="")

    p_at = sub.add_parser("add-topic", help="Add a new topic to an existing submodule.")
    p_at.add_argument("--module", required=True)
    p_at.add_argument("--id", required=True)
    p_at.add_argument("--title", required=True)

    p_as = sub.add_parser("add-subtopic", help="Add a new subtopic to an existing topic.")
    p_as.add_argument("--topic", required=True)
    p_as.add_argument("--id", required=True)
    p_as.add_argument("--title", required=True)
    p_as.add_argument("--theory-focus", default="")
    p_as.add_argument("--weight", type=int, default=3)

    sub.add_parser("render", help="Regenerate PROGRESS.md and CURRICULUM.md.")
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    data_dir: Path = args.data_dir.expanduser().resolve()
    curriculum, progress, created_any = ensure_initialized(data_dir)

    dispatch = {
        "init": cmd_init,
        "status": cmd_status,
        "next": cmd_next,
        "list": cmd_list,
        "show": cmd_show,
        "start": cmd_start,
        "update": cmd_update,
        "log-exam": cmd_log_exam,
        "complete": cmd_complete,
        "add-module": cmd_add_module,
        "add-topic": cmd_add_topic,
        "add-subtopic": cmd_add_subtopic,
        "render": cmd_render,
    }
    dispatch[args.command](args, curriculum, progress, data_dir, created_any)


if __name__ == "__main__":
    main()
