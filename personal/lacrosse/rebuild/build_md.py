"""Render the winter rebuild plan to Markdown (WINTER-REBUILD.md).

Usage: python3 build_md.py [output path]
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import data_moves as dm  # noqa: E402
import data_plan as dp  # noqa: E402
import data_fuel as df  # noqa: E402

DAYS = [("mon", "Monday"), ("tue", "Tuesday"), ("wed", "Wednesday"), ("thu", "Thursday"),
        ("fri", "Friday"), ("sat", "Saturday"), ("sun", "Sunday")]
PHASE_TAG = {2: "Phase 2 and later", 3: "Phase 3 only"}


def bullets(items):
    return "\n".join("- " + i for i in items)


def numbered(items):
    return "\n".join("%d. %s" % (n + 1, i) for n, i in enumerate(items))


def join_note(note, extra):
    note = note.rstrip(". ")
    return (note + ". " + extra) if note else extra


def item_rows(items):
    rows = ["| Move | Dose | Rest | Note |", "|---|---|---|---|"]
    for mid, dose, rest, note, flag in items:
        name = dm.MOVES[mid]["name"]
        if flag == "leg":
            note = join_note(note, "After Gate 0")
        rows.append("| %s | %s | %s | %s |" % (name, dose, rest, note))
    return "\n".join(rows)


def render():
    o = []
    a = o.append
    a("# Winter rebuild: Mon 14 Dec 2026 to Sun 28 Feb 2027\n")
    a("Generated from `personal/lacrosse/rebuild/` by `build_md.py`. Edit the data files, not this file.")
    a("Health details stay out of this repo. The text only says \"the affected side\".\n")

    a("## Start here\n")
    a(bullets(dp.START_HERE) + "\n")

    g = dp.GATE0
    a("## " + g["title"] + "\n")
    a(g["why"] + "\n")
    a(numbered(g["do"]) + "\n")
    a("**%s**\n" % g["rest_title"])
    a(bullets(g["rest"]) + "\n")
    a("**%s**\n" % g["leg_list_title"])
    a(bullets(g["leg_list"]) + "\n")
    a("**What to tell the doctor**\n")
    a(bullets(g["tell"]) + "\n")
    a("**%s**\n" % dp.RED_FLAGS_TITLE)
    a(bullets(dp.RED_FLAGS) + "\n")
    a(dp.RED_FLAGS_NOTE + "\n")

    a("## Rules for every session\n")
    a("\n".join("%d. **%s.** %s" % (n + 1, t, d) for n, (t, d) in enumerate(dp.RULES)) + "\n")

    a("## Calendar\n")
    a("| Week | Dates | Block | Focus |\n|---|---|---|---|")
    for wk, start, end, block, focus in dp.WEEKS:
        a("| %d | %s to %s | %s | %s |" % (wk, start, end, block, focus))
    a("")
    a(bullets(dp.CALENDAR_NOTE) + "\n")

    a("## Targets\n")
    a("\n".join("- **%s:** %s" % t for t in dp.TARGETS) + "\n")
    a(dp.TARGET_NOTE + "\n")

    for ph in dp.PHASES:
        a("## " + ph["name"] + "\n")
        a("**When:** " + ph["when"] + "\n")
        a("**Goal:** " + ph["goal"] + "\n")
        a("**Week shape:** " + ph["week"] + "\n")
        a(bullets(ph["stages"]) + "\n")
        if ph["changed"]:
            a(ph["changed"] + "\n")
        a("**Every day in this phase**\n")
        a(bullets(dp.DAILY[ph["id"]]) + "\n")
        for key, dayname in DAYS:
            d = ph["days"][key]
            a("### %s: %s (%s)\n" % (dayname, d["title"], d["load"]))
            a("%s. Morning: %s\n" % (d["when"].rstrip("."), d["morning"]))
            for bname, bnote, items in d["blocks"]:
                a("**%s**%s\n" % (bname, (" " + bnote) if bnote else ""))
                a(item_rows(items) + "\n")
            if d["notes"]:
                a(bullets(d["notes"]) + "\n")
        if ph["id"] == 1:
            a("### " + dp.GATE1["title"] + "\n")
            a(numbered(dp.GATE1["items"]) + "\n")
            a(dp.GATE1["else"] + "\n")
        if ph["id"] == 2:
            a("### Running ladder\n")
            a("**Before step 2, all at 0 to 1 out of 10**\n")
            a(bullets(dp.RUN_PRECHECK) + "\n")
            a("\n".join("%d. %s%s" % (n + 1, s, (" " + note) if note else "") for n, (s, note) in enumerate(dp.RUN_LADDER)) + "\n")
            a(bullets(dp.RUN_RULES) + "\n")
            a("### How the leg lifts progress\n")
            a("\n".join("- **%s:** %s" % t for t in dp.LEG_PROGRESS) + "\n")
            a("### " + dp.GATE2["title"] + "\n")
            a(numbered(dp.GATE2["items"]) + "\n")
            a(dp.GATE2["else"] + "\n")
        if ph["id"] == 3:
            a("### Back to games\n")
            a(numbered(dp.RETURN_TO_PLAY) + "\n")

    a("## Light weeks\n")
    for wk in sorted(dp.LIGHT_WEEKS):
        lw = dp.LIGHT_WEEKS[wk]
        a("### " + lw["title"] + "\n")
        a(bullets(lw["points"]) + "\n")

    a("## Tests and measurements\n")
    for t in dp.TESTS:
        a("### %s\n" % t["name"])
        a("**When:** %s\n" % t["when"])
        a(numbered(t["steps"]) + "\n")
        a("**Pass:** %s\n" % t["pass"])

    a("## Food\n")
    a("| When | Calories | Protein | Carbs | Fat |\n|---|---|---|---|---|")
    for row in df.FOOD_TARGETS:
        a("| %s | %s | %s | %s | %s |" % row)
    a("")
    a(bullets(df.FOOD_RULES) + "\n")
    a("**Where the cut comes from**\n")
    a("\n".join("- **%s:** %s" % t for t in df.FOOD_CUTS) + "\n")
    a(df.SAMPLE_NOTE + "\n")
    for sd in df.SAMPLE_DAYS:
        a("### %s\n" % sd["title"])
        a("| Time | Food | About |\n|---|---|---|")
        for when, food, about in sd["meals"]:
            a("| %s | %s | %s |" % (when, food, about))
        a("\n**Total:** %s\n" % sd["total"])
    a("### Swaps\n")
    a("\n".join("- **%s:** %s" % t for t in df.FOOD_SWAPS) + "\n")
    a("### Eating out and holidays\n")
    a(bullets(df.EATING_OUT) + "\n")

    a("## Supplements\n")
    a(bullets(df.SUPP_RULES) + "\n")

    def supp_table(rows):
        out = ["| What | Dose | When | Why |", "|---|---|---|---|"]
        for r in rows:
            out.append("| %s | %s | %s | %s |" % r)
        return "\n".join(out)

    a("### Worth it\n")
    a(supp_table(df.SUPP_CORE) + "\n")
    a("### Small gains\n")
    a(supp_table(df.SUPP_SMALL) + "\n")
    a("### Later, once you are playing again\n")
    a(supp_table(df.SUPP_LATER) + "\n")
    a("### Daily timing\n")
    a("\n".join("- **%s:** %s" % t for t in df.SUPP_SCHEDULE) + "\n")
    a("### Skip\n")
    a(bullets(df.SUPP_SKIP) + "\n")

    a("## Recovery\n")
    a("\n".join("- **%s:** %s" % t for t in df.RECOVERY) + "\n")

    a("## The snowboarding trip\n")
    a("**Deciding**\n")
    a(bullets(df.TRIP_DECIDE) + "\n")
    a("**If you are cleared to ride**\n")
    a(bullets(df.TRIP_RIDE) + "\n")
    a("**Travel**\n")
    a(bullets(df.TRIP_TRAVEL) + "\n")

    a("## Lock-in system\n")
    a("\n".join("- **%s:** %s" % t for t in df.LOCK_IN) + "\n")

    a("## What the plan still needs\n")
    a(numbered(df.NEED_FROM_YOU) + "\n")

    a("## How to do every move\n")
    for gid, gname in dm.GROUPS:
        moves = [m for m in dm.MOVES.values() if m["group"] == gid]
        if not moves:
            continue
        a("### %s\n" % gname)
        for m in moves:
            tags = [x for x in (m["dose"], PHASE_TAG.get(m["phase"], "")) if x]
            a("**%s**%s\n" % (m["name"], (" (" + "; ".join(tags) + ")") if tags else ""))
            a(numbered(m["steps"]))
            extra = []
            if m["feel"]:
                extra.append("Feel: " + m["feel"])
            if m["fix"]:
                extra.append("Fix: " + m["fix"])
            if m["progress"]:
                extra.append("Progress: " + m["progress"])
            a("\n" + bullets(extra) + "\n")
        if gid == "stretch":
            a("**Not yet, on the affected side.** The physical therapist decides when hip stretching starts.\n")
            a(bullets(dm.STRETCH_NOT_YET) + "\n")

    a("## Sources\n")
    a(bullets(df.SOURCES) + "\n")
    return "\n".join(o)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "WINTER-REBUILD.md")
    text = render()
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(out, len(text), "chars", len(text.split()), "words")
