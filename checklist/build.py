#!/usr/bin/env python3
"""Rebuild CHECKLIST.md from checklist/problems.json and revision.json.

revision.json is only read, never written. Run from anywhere:
    python3 checklist/build.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_RATING = 5


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def bar(done, total, width=20):
    filled = max(done * width // total, 1) if done else 0
    return "█" * filled + "░" * (width - filled)


def leetcode(slug, title, number):
    return f"[{number}. {cell(title)}](https://leetcode.com/problems/{slug}/)"


def my_solution(slug, entry):
    folder = f"problems/{str(entry.get('id', '')).zfill(4)}-{slug}"
    return f"[solution]({folder})" if (ROOT / folder).is_dir() else ""


def my_rating(entry):
    rating = entry.get("rating")
    return "★" * rating + "☆" * (MAX_RATING - rating) if rating else ""


def build(plan, log):
    solved = {s: e for s, e in log.items() if e.get("solves", 0) > 0}
    done = [p for p in plan if p["slug"] in solved]
    core = [p for p in plan if p["core"]]
    core_done = [p for p in core if p["slug"] in solved]
    todo = [p for p in plan if p["slug"] not in solved]

    out = [
        "# DSA 200 checklist",
        "",
        "Ticks itself from `revision.json`. Do not edit by hand: changes are overwritten.",
        "",
        f"**All: {len(done)} / {len(plan)}** `{bar(len(done), len(plan))}`  ",
        f"**Core ⭐: {len(core_done)} / {len(core)}** `{bar(len(core_done), len(core))}`",
        "",
    ]
    if todo:
        out += ["## Up next", ""]
        out += [
            f"{i}. {leetcode(p['slug'], p['title'], p['id'])} · {p['level']} · {p['pattern']}"
            + (" ⭐" if p["core"] else "")
            for i, p in enumerate(todo[:5], 1)
        ]
        out.append("")

    topics = list(dict.fromkeys(p["topic"] for p in plan))
    out += ["## Progress", "", "| Topic | Done | |", "| --- | --- | --- |"]
    for topic in topics:
        rows = [p for p in plan if p["topic"] == topic]
        count = sum(p["slug"] in solved for p in rows)
        out.append(f"| {topic} | {count} / {len(rows)} | `{bar(count, len(rows), 10)}` |")
    out.append("")

    for topic in topics:
        out += [f"## {topic}", ""]
        in_topic = [p for p in plan if p["topic"] == topic]
        for pattern in dict.fromkeys(p["pattern"] for p in in_topic):
            out += [
                f"### {pattern}",
                "",
                "| | # | Problem | Level | My rating | Revise on | Mine |",
                "| --- | --- | --- | --- | --- | --- | --- |",
            ]
            for p in in_topic:
                if p["pattern"] != pattern:
                    continue
                entry = solved.get(p["slug"])
                mine = (
                    [my_rating(entry), entry.get("next") or "", my_solution(p["slug"], entry)]
                    if entry
                    else ["", "", ""]
                )
                out.append(
                    "| "
                    + " | ".join(
                        [
                            "✅" if entry else "⬜",
                            str(p["n"]),
                            leetcode(p["slug"], p["title"], p["id"]) + (" ⭐" if p["core"] else ""),
                            p["level"],
                            *mine,
                        ]
                    )
                    + " |"
                )
            out.append("")

    planned = {p["slug"] for p in plan}
    extra = [(s, e) for s, e in solved.items() if s not in planned]
    if extra:
        out += [
            f"## Solved outside the 200 ({len(extra)})",
            "",
            "| | Problem | Level | My rating | Revise on | Mine |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        for slug, e in sorted(extra, key=lambda x: (x[1].get("first") or "", x[0])):
            out.append(
                f"| ✅ | {leetcode(slug, e.get('title', slug), e.get('id', '?'))} | {e.get('level', '')} "
                f"| {my_rating(e)} | {e.get('next') or ''} | {my_solution(slug, e)} |"
            )
        out.append("")
    return "\n".join(out)


def main():
    plan = json.loads((ROOT / "checklist/problems.json").read_text(encoding="utf-8"))
    log = json.loads((ROOT / "revision.json").read_text(encoding="utf-8")).get("problems", {})
    (ROOT / "CHECKLIST.md").write_text(build(plan, log), encoding="utf-8")


if __name__ == "__main__":
    main()
