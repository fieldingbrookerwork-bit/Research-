"""Render the winter rebuild plan to the page that is published as an Artifact.

Usage: python3 build_page.py <output.html>
The output has no doctype, html, head or body tags: the publish step wraps it.
"""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import data_moves as dm  # noqa: E402
import data_plan as dp  # noqa: E402
import data_fuel as df  # noqa: E402

DAYS = [("mon", "Mon", "Monday"), ("tue", "Tue", "Tuesday"), ("wed", "Wed", "Wednesday"), ("thu", "Thu", "Thursday"),
        ("fri", "Fri", "Friday"), ("sat", "Sat", "Saturday"), ("sun", "Sun", "Sunday")]
TABS = [("today", "Today"), ("week", "Week"), ("plan", "Plan"), ("moves", "Moves"), ("tests", "Tests"),
        ("food", "Food"), ("supps", "Supplements"), ("recover", "Recover"), ("log", "Log")]
PHASE_TAG = {2: "Phase 2 and later", 3: "Phase 3 only"}
LIFT_MOVES = ["bench", "paused_bench", "incline", "db_bench", "db_shoulder_press", "landmine", "chinup", "weighted_chin",
              "cs_db_row", "cs_bar_row", "one_arm_row", "hip_thrust", "leg_curl", "leg_curl_1", "leg_ext", "leg_ext_1",
              "box_squat", "trap_dl", "split_squat", "step_up", "db_rdl"]


def e(s):
    return html.escape(str(s), quote=True)


def ul(items, cls=""):
    return "<ul%s>%s</ul>" % ((' class="%s"' % cls) if cls else "", "".join("<li>%s</li>" % e(i) for i in items))


def ol(items):
    return "<ol>%s</ol>" % "".join("<li>%s</li>" % e(i) for i in items)


def move_body(m):
    out = [ol(m["steps"])]
    if m["feel"]:
        out.append('<p><span class="k">Feel</span>%s</p>' % e(m["feel"]))
    if m["fix"]:
        out.append('<p><span class="k">Fix</span>%s</p>' % e(m["fix"]))
    if m["progress"]:
        out.append('<p><span class="k">Progress</span>%s</p>' % e(m["progress"]))
    return '<div class="mv-body">%s</div>' % "".join(out)


def item_html(item):
    mid, dose, rest, note, flag = item
    m = dm.MOVES[mid]
    meta = []
    if rest:
        meta.append("<span>rest %s</span>" % e(rest))
    if flag == "leg":
        meta.append('<span class="tag-gate">after Gate 0</span>')
    if note:
        meta.append("<span>%s</span>" % e(note))
    meta_html = ('<span class="mv-meta">%s</span>' % "".join(meta)) if meta else ""
    return ('<details class="mv%s"><summary><span class="mv-name">%s</span><span class="mv-dose">%s</span>%s</summary>%s</details>'
            % (" waits" if flag == "leg" else "", e(m["name"]), e(dose), meta_html, move_body(m)))


def day_card(d, dayname):
    out = ['<article class="day">',
           '<div class="day-head"><div><span class="chip">%s</span></div><h3>%s</h3><p class="when">%s</p></div>'
           % (e(d["load"]), e(d["title"]), e(d["when"])),
           '<p class="morning">Morning: %s</p>' % e(d["morning"])]
    if any(i[4] == "leg" for _, _, items in d["blocks"] for i in items):
        out.append('<p class="gate-note">Gate 0 is not passed yet. Skip every line marked After Gate 0.</p>')
    for bname, bnote, items in d["blocks"]:
        out.append('<div class="block"><h4>%s</h4>' % e(bname))
        if bnote:
            out.append('<p class="block-note">%s</p>' % e(bnote))
        out.append("".join(item_html(i) for i in items))
        out.append("</div>")
    if d["notes"]:
        out.append('<div class="daynotes">%s</div>' % ul(d["notes"]))
    out.append("</article>")
    return "".join(out)


def phase_seg():
    return ('<div class="seg" role="group" aria-label="Phase">%s</div>'
            % "".join('<button type="button" class="phase-btn" data-phase="%d" aria-pressed="false">Phase %d</button>' % (p["id"], p["id"])
                      for p in dp.PHASES))


def kv(pairs):
    return '<div class="kv">%s</div>' % "".join(
        '<div><span class="k">%s</span><span class="v">%s</span></div>' % (e(k), e(v)) for k, v in pairs)


def view_today():
    g = dp.GATE0
    o = ['<section class="view" id="view-today" role="tabpanel">',
         '<div class="stack"><h2 id="today-date">Today</h2><p class="lede" id="today-week"></p></div>',
         '<p class="call note" id="prestart" hidden>The block starts Monday 14 Dec. This is Monday\'s session.</p>',
         '<details class="call warn" id="gate0-call" open><summary><h3 id="gate0-title">%s</h3></summary>' % e(g["title"]),
         "<p>%s</p>" % e(g["why"]), ol(g["do"]),
         '<p class="call-k">%s</p>' % e(g["rest_title"]), ul(g["rest"]),
         '<details class="sub"><summary>%s</summary>%s</details>' % (e(g["leg_list_title"]), ul(g["leg_list"])),
         '<details class="sub"><summary>What to tell the doctor</summary>%s</details>' % ul(g["tell"]),
         '<label class="check-row"><input type="checkbox" id="gate0-done"><span>Done: a sports medicine or orthopedic doctor has examined me, the X-ray has been read, the doctor said yes to the Phase 1 leg list, and no MRI is waiting.</span></label>',
         "</details>",
         '<details class="call stop" id="redflags" open><summary><h3>%s</h3></summary>%s<p>%s</p></details>' % (e(dp.RED_FLAGS_TITLE), ul(dp.RED_FLAGS), e(dp.RED_FLAGS_NOTE)),
         '<div class="stack"><div class="row">%s</div><p class="small">Change phase only after you pass that phase\'s gate. The gates are on the Plan tab.</p></div>' % phase_seg(),
         '<div class="days" role="group" aria-label="Day of the week">%s</div>' % "".join(
             '<button type="button" class="daybtn" aria-pressed="false">%s <span class="dnum"></span></button>' % short[0]
             for _, short, _ in DAYS),
         '<div class="call note" id="light-banner" hidden><h3 id="light-title"></h3><ul id="light-points"></ul></div>',
         '<div id="today-card"></div>',
         '<div class="card"><div class="row" style="justify-content:space-between"><h3>Daily scorecard</h3><span class="chip" id="sc-count">0 of 5</span></div>']
    for key, label in [("sleep", "Slept 9 hours"), ("food", "Hit protein and calories"), ("hip", "Hip block done. Before Gate 0: rested the leg"),
                       ("session", "Did the session and logged it"), ("weigh", "Weighed in")]:
        o.append('<label class="check-row"><input type="checkbox" id="sc-%s"><span>%s</span></label>' % (key, label))
    o.append('<p class="small">Aim for 32 of 35 in a week.</p></div>')
    o.append('<div class="card"><h3>Every day</h3>%s</div>' % "".join(
        '<div class="daily" data-phase="%d" hidden>%s</div>' % (k, ul(v)) for k, v in sorted(dp.DAILY.items())))
    o.append("</section>")
    return "".join(o)


def view_week():
    o = ['<section class="view" id="view-week" role="tabpanel" hidden>',
         '<div class="stack"><h2>The week</h2><div class="row">%s</div></div>' % phase_seg()]
    for ph in dp.PHASES:
        o.append('<div class="week stack" data-phase="%d" hidden>' % ph["id"])
        o.append('<div class="stack"><h3>%s</h3><p class="lede">%s</p><p class="small">%s</p></div>' % (e(ph["name"]), e(ph["week"]), e(ph["when"])))
        o.append('<div class="call"><p class="call-k">How this phase runs</p>%s</div>' % ul(ph["stages"]))
        for key, short, full in DAYS:
            d = ph["days"][key]
            o.append('<details class="daywrap" data-day="%s"><summary><span class="dw-day">%s</span><span class="dw-title">%s<span class="dw-load">%s</span></span></summary>%s</details>'
                     % (key, short, e(d["title"]), e(d["load"]), day_card(d, full)))
        o.append("</div>")
    o.append("</section>")
    return "".join(o)


def view_plan():
    o = ['<section class="view" id="view-plan" role="tabpanel" hidden>',
         '<div class="stack"><h2>The plan</h2>%s</div>' % ul(dp.START_HERE),
         '<div class="card"><h3>Rules for every session</h3>%s</div>' % kv(dp.RULES),
         '<div class="card"><h3>Calendar</h3>']
    months = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    def short(d):
        y, m, day = d.split("-")
        return "%d %s" % (int(day), months[int(m)])
    for wk, start, end, block, focus in dp.WEEKS:
        o.append('<div class="entry" data-week="%d"><div class="e-main">Week %d: %s to %s</div><div class="e-num">%s</div><div class="e-sub">%s</div></div>'
                 % (wk, wk, short(start), short(end), e(block), e(focus)))
    o.append('<div class="call note">%s</div></div>' % ul(dp.CALENDAR_NOTE))
    o.append('<div class="card"><h3>Targets by Sun 28 Feb</h3>%s<p class="small">%s</p></div>' % (kv(dp.TARGETS), e(dp.TARGET_NOTE)))
    for ph in dp.PHASES:
        o.append('<div class="card"><h3>%s</h3><p class="small">%s</p><p>%s</p><p class="small">%s</p>' % (e(ph["name"]), e(ph["when"]), e(ph["goal"]), e(ph["week"])))
        o.append("<h4>How it runs</h4>" + ul(ph["stages"]))
        if ph["changed"]:
            o.append('<p class="call note">%s</p>' % e(ph["changed"]))
        if ph["id"] == 1:
            o.append('<div class="call warn"><p class="call-k">%s</p>%s<p>%s</p></div>' % (e(dp.GATE1["title"]), ol(dp.GATE1["items"]), e(dp.GATE1["else"])))
        if ph["id"] == 2:
            o.append('<h4>Running ladder</h4><p class="call-k">Before step 2, all at 0 to 1 out of 10</p>%s<ol class="ladder">%s</ol>' % (ul(dp.RUN_PRECHECK), "".join(
                '<li><span>%s%s</span></li>' % (e(s), ('<span class="sub">%s</span>' % e(n)) if n else "") for s, n in dp.RUN_LADDER)))
            o.append(ul(dp.RUN_RULES))
            o.append("<h4>How the leg lifts progress</h4>" + kv(dp.LEG_PROGRESS))
            o.append('<div class="call warn"><p class="call-k">%s</p>%s<p>%s</p></div>' % (e(dp.GATE2["title"]), ol(dp.GATE2["items"]), e(dp.GATE2["else"])))
        if ph["id"] == 3:
            o.append('<div class="call go"><p class="call-k">Back to games</p>%s</div>' % ol(dp.RETURN_TO_PLAY))
        o.append("</div>")
    o.append('<div class="card"><h3>Light weeks</h3>')
    for wk in sorted(dp.LIGHT_WEEKS):
        lw = dp.LIGHT_WEEKS[wk]
        o.append("<h4>%s</h4>%s" % (e(lw["title"]), ul(lw["points"])))
    o.append("</div>")
    o.append('<div class="card"><h3>What I still need from you</h3>%s</div>' % ol(df.NEED_FROM_YOU))
    o.append("</section>")
    return "".join(o)


def view_moves():
    o = ['<section class="view" id="view-moves" role="tabpanel" hidden>',
         '<div class="stack"><h2>Every move</h2><p class="lede">Tap a move for how to do it, what you should feel, and the fix when it goes wrong.</p>',
         '<div class="field"><label for="move-search">Find a move</label><input type="search" id="move-search" placeholder="bench, bridge, sled" autocomplete="off"></div>',
         '<p class="small" id="move-count">%d moves</p></div>' % len(dm.MOVES)]
    for gid, gname in dm.GROUPS:
        moves = [m for m in dm.MOVES.values() if m["group"] == gid]
        if not moves:
            continue
        o.append('<div class="libgroup stack"><h3>%s</h3><div>' % e(gname))
        for m in moves:
            tag = PHASE_TAG.get(m["phase"], "")
            tag_html = ('<span class="mv-meta"><span class="tag-phase">%s</span></span>' % e(tag)) if tag else ""
            o.append('<details class="mv" data-name="%s"><summary><span class="mv-name">%s</span><span class="mv-dose">%s</span>%s</summary>%s</details>'
                     % (e((m["name"] + " " + gname).lower()), e(m["name"]), e(m["dose"]), tag_html, move_body(m)))
        o.append("</div>")
        if gid == "stretch":
            o.append('<div class="call stop"><p class="call-k">Not yet, on the affected side</p>%s<p>The physical therapist decides when hip stretching starts.</p></div>' % ul(dm.STRETCH_NOT_YET))
        o.append("</div>")
    o.append("</section>")
    return "".join(o)


def view_tests():
    o = ['<section class="view" id="view-tests" role="tabpanel" hidden>',
         '<div class="stack"><h2>Tests and measurements</h2><p class="lede">These decide when each phase opens. Log the results on the Log tab.</p></div><div>']
    for t in dp.TESTS:
        o.append('<details class="mv"><summary><span class="mv-name">%s</span><span class="mv-meta"><span>%s</span></span></summary><div class="mv-body">%s<p><span class="k">Pass</span>%s</p></div></details>'
                 % (e(t["name"]), e(t["when"]), ol(t["steps"]), e(t["pass"])))
    o.append("</div></section>")
    return "".join(o)


def view_food():
    o = ['<section class="view" id="view-food" role="tabpanel" hidden>',
         '<div class="stack"><h2>Food</h2><p class="lede">Hold your weight until the doctor agrees to a cut. Then lose fat slowly, keep muscle and feed the healing. Protein stays high the whole time.</p></div>',
         '<div class="card"><h3>Daily targets</h3>']
    for when, cal, pro, carb, fat in df.FOOD_TARGETS:
        o.append('<div class="entry"><div class="e-main">%s</div><div class="e-num">%s cal</div><div class="e-sub">%s protein, %s carbs, %s fat</div></div>'
                 % (e(when), e(cal), e(pro), e(carb), e(fat)))
    o.append("%s</div>" % ul(df.FOOD_RULES))
    o.append('<div class="card"><h3>Where the cut comes from</h3>%s</div>' % kv(df.FOOD_CUTS))
    o.append('<p class="call note">%s</p>' % e(df.SAMPLE_NOTE))
    for sd in df.SAMPLE_DAYS:
        o.append('<div class="card"><h3>%s</h3>' % e(sd["title"]))
        for when, food, about in sd["meals"]:
            o.append('<div class="entry"><div class="e-main">%s</div><div class="small">%s</div><div class="e-sub">%s</div></div>' % (e(when), e(about), e(food)))
        o.append('<p><strong>Total:</strong> %s</p></div>' % e(sd["total"]))
    o.append('<div class="card"><h3>Swaps</h3>%s</div>' % kv(df.FOOD_SWAPS))
    o.append('<div class="card"><h3>Eating out and holidays</h3>%s</div>' % ul(df.EATING_OUT))
    o.append("</section>")
    return "".join(o)


def supp_list(rows):
    out = []
    for n, dose, when, why in rows:
        when_html = ("%s. " % e(when)) if when else ""
        out.append('<div class="entry"><div class="e-main">%s</div><div></div><div class="e-sub"><strong>%s.</strong> %s%s</div></div>'
                   % (e(n), e(dose), when_html, e(why)))
    return "".join(out)


def view_supps():
    o = ['<section class="view" id="view-supps" role="tabpanel" hidden>',
         '<div class="stack"><h2>Supplements</h2><p class="lede">A short list, ranked by how much each is worth. Food, sleep and training do far more than anything here.</p></div>',
         '<div class="call warn"><p class="call-k">Before you buy anything</p>%s</div>' % ul(df.SUPP_RULES),
         '<div class="card"><h3>Worth it</h3>%s</div>' % supp_list(df.SUPP_CORE),
         '<div class="card"><h3>Small gains</h3>%s</div>' % supp_list(df.SUPP_SMALL),
         '<div class="card"><h3>Later, once you are playing again</h3>%s</div>' % supp_list(df.SUPP_LATER),
         '<div class="card"><h3>Daily timing</h3>%s</div>' % kv(df.SUPP_SCHEDULE),
         '<div class="card"><h3>Skip</h3>%s</div>' % ul(df.SUPP_SKIP),
         '<details class="call"><summary><h3>Sources</h3></summary>%s</details>' % ul(df.SOURCES, "small"),
         "</section>"]
    return "".join(o)


def view_recover():
    o = ['<section class="view" id="view-recover" role="tabpanel" hidden>',
         '<div class="stack"><h2>Recover</h2><p class="lede">Sleep and healing rules, the trip, and the system that keeps you locked in.</p></div>',
         '<div class="card"><h3>Recovery</h3>%s</div>' % kv(df.RECOVERY),
         '<div class="card"><h3>The snowboarding trip</h3><h4>Deciding</h4>%s<h4>If you are cleared to ride</h4>%s<h4>Travel</h4>%s</div>'
         % (ul(df.TRIP_DECIDE), ul(df.TRIP_RIDE), ul(df.TRIP_TRAVEL)),
         '<div class="card"><h3>Lock-in system</h3>%s</div>' % kv(df.LOCK_IN),
         "</section>"]
    return "".join(o)


def field(fid, label, typ="number", hint="", attrs=""):
    return ('<div class="field"><label for="%s">%s</label><input type="%s" id="%s" %s>%s</div>'
            % (fid, e(label), typ, fid, attrs, ('<span class="hint">%s</span>' % e(hint)) if hint else ""))


def view_log():
    o = ['<section class="view" id="view-log" role="tabpanel" hidden>',
         '<div class="stack"><h2>Log</h2><p class="lede">No log, no weight increase. Thirty seconds after each lift is enough.</p><p class="status" id="log-status" role="status"></p></div>',
         '<div class="stats">'
         '<div class="stat"><div class="n" id="st-avg">n/a</div><div class="l" id="st-avg-l">7-day average, lb</div></div>'
         '<div class="stat"><div class="n" id="st-chg">n/a</div><div class="l">Change from the week before</div></div>'
         '<div class="stat"><div class="n" id="st-waist">n/a</div><div class="l" id="st-waist-l">Waist, in</div></div>'
         '<div class="stat"><div class="n" id="st-score">0/35</div><div class="l">Scorecard, last 7 days</div></div>'
         '</div>',
         '<form class="card" id="d-form" novalidate><h3>Morning check-in</h3><div class="grid2">',
         field("d-date", "Date", "date"),
         field("d-weight", "Weight, lb", "number", "", 'inputmode="decimal" step="0.1"'),
         field("d-waist", "Waist, in", "number", "Mondays", 'inputmode="decimal" step="0.1"'),
         field("d-pain", "Hip, 0 to 10", "number", "Before you get up", 'inputmode="numeric" step="1"'),
         field("d-sleep", "Sleep, hours", "number", "", 'inputmode="decimal" step="0.25"'),
         field("d-note", "Note", "text", "Optional", 'maxlength="300"'),
         '</div><div class="row"><button class="btn" type="submit" id="d-save" disabled>Save day</button><span class="status" id="d-status" role="status"></span></div></form>',
         '<form class="card" id="l-form" novalidate><h3>Log a lift</h3><div class="grid2">',
         field("l-date", "Date", "date"),
         '<div class="field"><label for="l-move">Lift</label><select id="l-move"></select></div>',
         '<div class="field" id="l-other-wrap" hidden><label for="l-other">Name of the lift</label><input type="text" id="l-other" maxlength="80"></div>',
         field("l-weight", "Weight, lb", "number", "Leave empty for bodyweight", 'inputmode="decimal" step="0.5"'),
         field("l-reps", "Reps per set", "text", "Like 6,6,6,5", 'inputmode="text" autocomplete="off"'),
         '<div class="field"><label for="l-left">Reps left on the last set</label><select id="l-left"><option value="2">2</option><option value="0">0</option><option value="1">1</option><option value="3">3</option><option value="4">4 or more</option></select></div>',
         field("l-note", "Note", "text", "Optional", 'maxlength="200"'),
         '</div><div class="row"><button class="btn" type="submit" id="l-save" disabled>Save lift</button><span class="status" id="l-status" role="status"></span></div></form>',
         '<form class="card" id="c-form" novalidate><h3>Sunday hip check</h3><p class="small">The hip check starts after Gate 0. Before that, log your thigh sizes only.</p><div class="grid2">',
         field("c-date", "Date", "date"),
         field("c-walk", "Walk, worst pain 0 to 10", "number", "", 'inputmode="numeric" step="1"'),
         field("c-box", "Lowest pain-free box, in", "number", "", 'inputmode="decimal" step="0.5"'),
         '<div class="field"><label for="c-bridge">Single-leg bridge x 15</label><select id="c-bridge"><option value="">Not done</option><option value="pass">Pass</option><option value="not yet">Not yet</option></select></div>',
         '<div class="field"><label for="c-stance">Single-leg stance 30 s</label><select id="c-stance"><option value="">Not done</option><option value="pass">Pass</option><option value="not yet">Not yet</option></select></div>',
         field("c-sit", "Sitting 30 min, pain 0 to 10", "number", "", 'inputmode="numeric" step="1"'),
         field("c-thigh-a", "Thigh, affected side, in", "number", "", 'inputmode="decimal" step="0.25"'),
         field("c-thigh-o", "Thigh, other side, in", "number", "", 'inputmode="decimal" step="0.25"'),
         field("c-step", "Running ladder step", "number", "Phase 2 and 3", 'inputmode="numeric" step="1"'),
         field("c-note", "Note", "text", "Optional", 'maxlength="300"'),
         '</div><div class="row"><button class="btn" type="submit" id="c-save" disabled>Save check</button><span class="status" id="c-status" role="status"></span></div></form>',
         '<div class="card"><h3>Recent days</h3><div id="days-list"></div></div>',
         '<div class="card"><h3>Recent lifts</h3><div id="lifts-list"></div></div>',
         '<div class="card"><h3>Sunday checks</h3><div id="checks-list"></div></div>',
         '<p class="small">Your log is saved with this page. Anyone you share the page with can see it.</p>',
         "</section>"]
    return "".join(o)


def render():
    css = open(os.path.join(HERE, "page.css"), encoding="utf-8").read()
    js = open(os.path.join(HERE, "page.js"), encoding="utf-8").read()
    data = {
        "start": dp.WEEKS[0][1], "end": dp.WEEKS[-1][2],
        "weeks": [dict(n=w[0], start=w[1], end=w[2], block=w[3], focus=w[4]) for w in dp.WEEKS],
        "light": {str(k): v for k, v in dp.LIGHT_WEEKS.items()},
        "gate0Title": dp.GATE0["title"],
        "liftMoves": [dm.MOVES[i]["name"] for i in LIFT_MOVES],
    }
    data_json = json.dumps(data, ensure_ascii=True).replace("<", "\\u003c")
    tabs = "".join('<button type="button" class="tab" role="tab" data-view="%s" aria-selected="false">%s</button>' % t for t in TABS)
    parts = [
        "<title>Winter rebuild</title>",
        '<meta name="claude:search" content="A winter training plan page for a lacrosse defender. It shows today\'s session, the week, three phases with gates, a library of moves with how-to steps, tests, food and supplement guides, and recovery rules. A log saves morning weight, waist, lifts and a weekly check. Works like a training app with tabs.">',
        '<meta name="claude:viewport-fit-sides" content="cover">',
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap">',
        "<style>%s</style>" % css,
        '<header class="mast wrap"><div class="eyebrow" id="mast-eyebrow">Week 14</div><h1>Winter rebuild</h1>'
        '<p class="sub">Mon 14 Dec to Sun 28 Feb. Get the hip checked, build the upper body, lose fat slowly, bring the legs back one gate at a time.</p></header>',
        '<nav class="tabs" aria-label="Sections"><div class="wrap" role="tablist">%s</div></nav>' % tabs,
        '<main class="wrap">',
        view_today(), view_week(), view_plan(), view_moves(), view_tests(), view_food(), view_supps(), view_recover(), view_log(),
        "</main>",
        '<script type="application/json" id="wr-data">%s</script>' % data_json,
        "<script>%s</script>" % js,
    ]
    return "\n".join(parts)


if __name__ == "__main__":
    out = sys.argv[1]
    text = render()
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(out, len(text), "bytes")
