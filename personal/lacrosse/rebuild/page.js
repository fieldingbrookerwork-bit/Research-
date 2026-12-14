(function () {
  "use strict";

  var DATA = JSON.parse(document.getElementById("wr-data").textContent);
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  // ---------------------------------------------------------------- dates
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function ymd(d) { return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
  function parseYmd(s) { var p = s.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function addDays(s, n) { var d = parseYmd(s); d.setDate(d.getDate() + n); return ymd(d); }
  var DAYKEYS = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"];
  var DAYNAMES = { mon: "Monday", tue: "Tuesday", wed: "Wednesday", thu: "Thursday", fri: "Friday", sat: "Saturday", sun: "Sunday" };
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function nice(s) { var d = parseYmd(s); return DAYNAMES[DAYKEYS[d.getDay()]] + " " + d.getDate() + " " + MONTHS[d.getMonth()]; }
  function shortDate(s) { var d = parseYmd(s); return d.getDate() + " " + MONTHS[d.getMonth()]; }
  function weekFor(s) {
    for (var i = 0; i < DATA.weeks.length; i++) {
      if (s >= DATA.weeks[i].start && s <= DATA.weeks[i].end) return DATA.weeks[i];
    }
    return null;
  }
  function mondayOf(s) { var d = parseYmd(s); return addDays(s, -((d.getDay() + 6) % 7)); }
  function isPhaseBlock(b) { return /Phase \d/.test(b); }
  function blockPhase(b) { var m = /Phase (\d)/.exec(b); return m ? +m[1] : 0; }

  // ---------------------------------------------------------------- browser storage (conveniences only)
  function lsGet(k, def) { try { var v = localStorage.getItem(k); return v === null ? def : v; } catch (e) { return def; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* private window */ } }

  var today = ymd(new Date());
  var viewDate = today < DATA.start ? DATA.start : today;
  var phase = parseInt(lsGet("wr.phase", "1"), 10);
  if ([1, 2, 3].indexOf(phase) < 0) phase = 1;
  var gate0 = lsGet("wr.gate0", "0") === "1";

  // ---------------------------------------------------------------- tabs
  var VIEWS = ["today", "week", "plan", "moves", "tests", "food", "supps", "recover", "log"];
  function showView(name) {
    if (VIEWS.indexOf(name) < 0) name = "today";
    $$(".view").forEach(function (v) { v.hidden = v.id !== "view-" + name; });
    $$(".tab").forEach(function (t) {
      var on = t.getAttribute("data-view") === name;
      t.setAttribute("aria-selected", on ? "true" : "false");
      if (on && t.scrollIntoView) t.scrollIntoView({ block: "nearest", inline: "center" });
    });
  }
  function currentHash() { return (location.hash || "").replace(/^#/, ""); }
  $$(".tab").forEach(function (t) {
    t.addEventListener("click", function () {
      var name = t.getAttribute("data-view");
      if (currentHash() === name) showView(name); else location.hash = name;
      window.scrollTo(0, 0);
    });
  });
  window.addEventListener("hashchange", function () { showView(currentHash()); });
  $$("[data-go]").forEach(function (a) {
    a.addEventListener("click", function (e) { e.preventDefault(); location.hash = a.getAttribute("data-go"); window.scrollTo(0, 0); });
  });

  // ---------------------------------------------------------------- phase and gate
  function applyPhase() {
    $$(".phase-btn").forEach(function (b) { b.setAttribute("aria-pressed", +b.getAttribute("data-phase") === phase ? "true" : "false"); });
    $$(".week").forEach(function (w) { w.hidden = +w.getAttribute("data-phase") !== phase; });
    $$(".daily").forEach(function (d) { d.hidden = +d.getAttribute("data-phase") !== phase; });
    renderToday();
  }
  function applyGate() {
    document.body.classList.toggle("gate0-done", gate0);
    var box = $("#gate0-done");
    if (box && box.checked !== gate0) box.checked = gate0;
    var call = $("#gate0-call");
    if (call) {
      $("#gate0-title").textContent = gate0 ? "Gate 0 passed: the Phase 1 leg list is on" : DATA.gate0Title;
      call.classList.toggle("warn", !gate0);
      call.classList.toggle("go", gate0);
    }
  }
  $$(".phase-btn").forEach(function (b) {
    b.addEventListener("click", function () {
      phase = +b.getAttribute("data-phase");
      lsSet("wr.phase", String(phase));
      applyPhase();
      savePlanState();
    });
  });
  var gateBox = $("#gate0-done");
  if (gateBox) {
    gateBox.addEventListener("change", function () {
      gate0 = gateBox.checked;
      lsSet("wr.gate0", gate0 ? "1" : "0");
      applyGate();
      $("#gate0-call").open = !gate0;
      var rf = $("#redflags"); if (rf) rf.open = !gate0;
      savePlanState();
    });
  }

  // ---------------------------------------------------------------- today
  var SC = ["sleep", "food", "hip", "session", "weigh"];
  var scTimer = null;

  function renderToday() {
    var w = weekFor(viewDate);
    var key = DAYKEYS[parseYmd(viewDate).getDay()];
    var eyebrow = $("#mast-eyebrow");
    if (today < DATA.start) eyebrow.textContent = "Starts Monday 14 Dec";
    else if (today > DATA.end) eyebrow.textContent = "Block finished";
    else { var tw = weekFor(today); eyebrow.textContent = "Week " + tw.n + " · " + (isPhaseBlock(tw.block) ? "Phase " + phase : tw.block); }

    $("#today-date").textContent = nice(viewDate) + (viewDate === today ? " · today" : "");
    var lede = "Outside the block dates";
    if (w) {
      if (!isPhaseBlock(w.block) || blockPhase(w.block) === phase) lede = "Week " + w.n + ": " + w.focus;
      else lede = "Week " + w.n + ". You are in Phase " + phase + ", so follow that phase.";
    }
    $("#today-week").textContent = lede;

    var mon = mondayOf(viewDate);
    $$(".daybtn").forEach(function (b, i) {
      var d = addDays(mon, i);
      b.setAttribute("data-date", d);
      b.setAttribute("aria-pressed", d === viewDate ? "true" : "false");
      b.classList.toggle("is-today", d === today);
      $(".dnum", b).textContent = parseYmd(d).getDate();
    });

    var src = $('.week[data-phase="' + phase + '"] details.daywrap[data-day="' + key + '"] .day');
    var slot = $("#today-card");
    while (slot.firstChild) slot.removeChild(slot.firstChild);
    if (src) slot.appendChild(src.cloneNode(true));

    var banner = $("#light-banner");
    var lw = w ? DATA.light[String(w.n)] : null;
    banner.hidden = !lw;
    if (lw) {
      $("#light-title").textContent = lw.title;
      var ul = $("#light-points");
      while (ul.firstChild) ul.removeChild(ul.firstChild);
      lw.points.forEach(function (p) { var li = document.createElement("li"); li.textContent = p; ul.appendChild(li); });
    }
    $("#prestart").hidden = !(today < DATA.start);
    loadScorecard();
  }
  $$(".daybtn").forEach(function (b) {
    b.addEventListener("click", function () { viewDate = b.getAttribute("data-date"); renderToday(); });
  });

  function scFromDom() { var o = {}; SC.forEach(function (k) { o[k] = $("#sc-" + k).checked; }); return o; }
  function scStored(date) {
    if (S.days[date] && S.days[date].checks) return S.days[date].checks;
    try { return JSON.parse(lsGet("wr.sc." + date, "{}")) || {}; } catch (e) { return {}; }
  }
  function loadScorecard() {
    var c = scStored(viewDate);
    SC.forEach(function (k) { var el = $("#sc-" + k); if (document.activeElement !== el) el.checked = !!c[k]; });
    scCount();
  }
  function scCount() {
    var n = 0; SC.forEach(function (k) { if ($("#sc-" + k).checked) n++; });
    $("#sc-count").textContent = n + " of 5";
  }
  SC.forEach(function (k) {
    $("#sc-" + k).addEventListener("change", function () {
      scCount();
      var date = viewDate, checks = scFromDom();
      lsSet("wr.sc." + date, JSON.stringify(checks));
      clearTimeout(scTimer);
      scTimer = setTimeout(function () {
        if (S.db && S.ready.days) saveDay(date, { checks: checks }).catch(function () { /* kept in this browser */ });
      }, 700);
    });
  });

  // ---------------------------------------------------------------- moves filter
  var search = $("#move-search");
  if (search) {
    search.addEventListener("input", function () {
      var q = search.value.trim().toLowerCase(), shown = 0;
      $$(".libgroup").forEach(function (g) {
        var any = false;
        $$("details.mv", g).forEach(function (m) {
          var hit = !q || m.getAttribute("data-name").indexOf(q) >= 0;
          m.hidden = !hit; if (hit) { any = true; shown++; }
        });
        g.hidden = !any;
      });
      $("#move-count").textContent = shown + (shown === 1 ? " move" : " moves");
    });
  }

  // ---------------------------------------------------------------- log (db capability)
  var S = { db: null, ready: { days: false, lifts: false, checks: false, plan: false }, days: {}, lifts: [], checks: [], plan: null, q: {} };
  var loadTimer = null;

  function setLog(msg, cls) { var el = $("#log-status"); el.textContent = msg; el.className = "status" + (cls ? " " + cls : ""); }
  function setStatus(id, msg, cls) { var el = $(id); el.textContent = msg; el.className = "status" + (cls ? " " + cls : ""); }
  function enableForms() {
    $("#d-save").disabled = !(S.db && S.ready.days);
    $("#l-save").disabled = !(S.db && S.ready.lifts);
    $("#c-save").disabled = !(S.db && S.ready.checks);
  }
  function allReady() { return S.ready.days && S.ready.lifts && S.ready.checks; }
  function markReady(k) {
    if (S.ready[k]) return;
    S.ready[k] = true; enableForms();
    if (allReady()) { clearTimeout(loadTimer); setLog("Log connected. Saved to this page.", "ok"); }
  }
  function queue(path, fn) {
    var p = (S.q[path] || Promise.resolve()).then(fn, fn);
    S.q[path] = p.catch(function () { /* next write still runs */ });
    return p;
  }
  function clone(o) { return JSON.parse(JSON.stringify(o || {})); }
  function num(v) { return typeof v === "number" && isFinite(v); }

  function saveDay(date, patch) {
    if (!S.db || !S.ready.days) return Promise.reject({ code: "not_ready" });
    var body = clone(S.days[date]);
    Object.keys(patch).forEach(function (k) { body[k] = patch[k]; });
    body.date = date;
    body.updated = new Date().toISOString();
    S.days[date] = body;
    return queue("days/" + date, function () { return S.db.doc("days/" + date).set(body); });
  }
  function savePlanState() {
    if (!S.db || !S.ready.plan) return;
    var body = { phase: phase, gate0: gate0, updated: new Date().toISOString() };
    queue("state/plan", function () { return S.db.doc("state/plan").set(body); }).catch(function () { /* stays local */ });
  }
  function dbError(e) {
    var code = e && e.code;
    if (code === "revoked" || code === "not_granted") setLog("The log is not available in this view. The plan still works.", "bad");
    else setLog("The log lost its connection. Reopen the page to reconnect.", "bad");
  }

  function avgWeight(days, endDate, span) {
    var sum = 0, n = 0;
    for (var i = 0; i < span; i++) { var x = days[addDays(endDate, -i)]; if (x && num(x.weight)) { sum += x.weight; n++; } }
    return n ? { avg: sum / n, n: n } : null;
  }
  function scoreWeek(days, endDate) {
    var n = 0;
    for (var i = 0; i < 7; i++) { var x = days[addDays(endDate, -i)]; if (x && x.checks) SC.forEach(function (k) { if (x.checks[k]) n++; }); }
    return n;
  }
  function latestWith(days, field) {
    return Object.keys(days).sort().reverse().filter(function (d) { return num(days[d][field]); });
  }
  window.__wr = { avgWeight: avgWeight, scoreWeek: scoreWeek, addDays: addDays, weekFor: weekFor, mondayOf: mondayOf, isPhaseBlock: isPhaseBlock, blockPhase: blockPhase };

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
  function fill(node, kids) { while (node.firstChild) node.removeChild(node.firstChild); kids.forEach(function (k) { node.appendChild(k); }); }

  function renderLog() {
    var a = avgWeight(S.days, today, 7), b = avgWeight(S.days, addDays(today, -7), 7);
    $("#st-avg").textContent = a ? a.avg.toFixed(1) : "n/a";
    $("#st-avg-l").textContent = a ? "7-day average, lb (" + a.n + (a.n === 1 ? " day" : " days") + ")" : "7-day average, lb";
    if (a && b) { var diff = a.avg - b.avg; $("#st-chg").textContent = (diff > 0 ? "+" : diff < 0 ? "−" : "") + Math.abs(diff).toFixed(1); }
    else $("#st-chg").textContent = "n/a";
    var wd = latestWith(S.days, "waist");
    $("#st-waist").textContent = wd.length ? String(S.days[wd[0]].waist) : "n/a";
    $("#st-waist-l").textContent = wd.length > 1 ? "Waist, in (was " + S.days[wd[1]].waist + ")" : "Waist, in";
    $("#st-score").textContent = scoreWeek(S.days, today) + "/35";

    var dkeys = Object.keys(S.days).sort().reverse().slice(0, 10);
    fill($("#days-list"), dkeys.length ? dkeys.map(function (d) {
      var x = S.days[d], row = el("div", "entry"), parts = [];
      row.appendChild(el("div", "e-main", nice(d)));
      row.appendChild(el("div", "", num(x.weight) ? x.weight + " lb" : ""));
      if (num(x.waist)) parts.push("waist " + x.waist + " in");
      if (num(x.pain)) parts.push("hip " + x.pain + "/10");
      if (num(x.sleep)) parts.push("sleep " + x.sleep + " h");
      if (x.checks) { var n = 0; SC.forEach(function (k) { if (x.checks[k]) n++; }); parts.push("scorecard " + n + "/5"); }
      if (x.note) parts.push(String(x.note));
      row.appendChild(el("div", "e-sub", parts.join(" · ")));
      return row;
    }) : [el("p", "small", "Nothing logged yet. Your first weigh-in shows up here.")]);

    fill($("#lifts-list"), S.lifts.length ? S.lifts.slice(0, 25).map(function (L) {
      var x = L.data, row = el("div", "entry");
      row.appendChild(el("div", "e-main", String(x.move || "Lift")));
      var del = el("button", "btn ghost", "Delete");
      del.type = "button";
      del.addEventListener("click", function () {
        if (del.getAttribute("data-armed") !== "1") { del.setAttribute("data-armed", "1"); del.textContent = "Tap again"; return; }
        del.disabled = true;
        S.db.doc("lifts/" + L.id).delete().catch(function () { del.disabled = false; del.textContent = "Delete"; del.removeAttribute("data-armed"); });
      });
      row.appendChild(del);
      var sub = [shortDate(String(x.date || today)), (num(x.weight) ? x.weight + " lb" : "bodyweight") + " x " + String(x.reps || "")];
      if (x.left !== undefined && x.left !== "") sub.push(String(x.left) + " left");
      if (x.note) sub.push(String(x.note));
      row.appendChild(el("div", "e-sub", sub.join(" · ")));
      return row;
    }) : [el("p", "small", "No sets logged yet. Log each lift as weight, reps per set, and reps left on the last set.")]);

    fill($("#checks-list"), S.checks.length ? S.checks.slice(0, 6).map(function (C) {
      var x = C.data, row = el("div", "entry"), parts = [];
      row.appendChild(el("div", "e-main", nice(C.id)));
      row.appendChild(el("div", "", num(x.box) ? "box " + x.box + " in" : ""));
      if (num(x.walk)) parts.push("walk " + x.walk + "/10");
      if (x.bridge) parts.push("bridge " + x.bridge);
      if (x.stance) parts.push("stance " + x.stance);
      if (num(x.sit)) parts.push("sitting " + x.sit + "/10");
      if (num(x.thighA) && num(x.thighO)) parts.push("thigh " + x.thighA + " vs " + x.thighO + " in");
      if (num(x.step)) parts.push("run step " + x.step);
      if (x.note) parts.push(String(x.note));
      row.appendChild(el("div", "e-sub", parts.join(" · ")));
      return row;
    }) : [el("p", "small", "No Sunday checks yet.")]);
  }

  function fillDayForm() {
    var d = $("#d-date").value, x = S.days[d] || {};
    [["#d-weight", "weight"], ["#d-waist", "waist"], ["#d-pain", "pain"], ["#d-sleep", "sleep"]].forEach(function (p) {
      var f = $(p[0]); if (document.activeElement !== f) f.value = num(x[p[1]]) ? x[p[1]] : "";
    });
    var n = $("#d-note"); if (document.activeElement !== n) n.value = x.note ? String(x.note) : "";
  }
  function readNum(id, lo, hi, label) {
    var raw = $(id).value.trim();
    if (raw === "") return { skip: true };
    var v = Number(raw);
    if (!isFinite(v) || v < lo || v > hi) return { error: label + " should be between " + lo + " and " + hi + "." };
    return { value: v };
  }

  function initForms() {
    $("#d-date").value = today; $("#l-date").value = today;
    $("#c-date").value = parseYmd(today).getDay() === 0 ? today : addDays(mondayOf(today), -1);
    var sel = $("#l-move");
    DATA.liftMoves.forEach(function (m) { var o = document.createElement("option"); o.value = m; o.textContent = m; sel.appendChild(o); });
    var other = document.createElement("option"); other.value = "__other"; other.textContent = "Other"; sel.appendChild(other);
    sel.addEventListener("change", function () { $("#l-other-wrap").hidden = sel.value !== "__other"; });
    $("#d-date").addEventListener("change", fillDayForm);

    $("#d-form").addEventListener("submit", function (e) {
      e.preventDefault();
      var date = $("#d-date").value, patch = {}, err = null;
      if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) { setStatus("#d-status", "Pick a date.", "bad"); return; }
      [["#d-weight", "weight", 100, 400, "Weight"], ["#d-waist", "waist", 20, 60, "Waist"], ["#d-pain", "pain", 0, 10, "Hip pain"], ["#d-sleep", "sleep", 0, 14, "Sleep"]].forEach(function (p) {
        var r = readNum(p[0], p[2], p[3], p[4]);
        if (r.error) err = err || r.error; else if (!r.skip) patch[p[1]] = r.value;
      });
      if (err) { setStatus("#d-status", err, "bad"); return; }
      var note = $("#d-note").value.trim(); if (note) patch.note = note.slice(0, 300);
      if (!Object.keys(patch).length) { setStatus("#d-status", "Enter at least one number.", "bad"); return; }
      $("#d-save").disabled = true; setStatus("#d-status", "Saving…");
      saveDay(date, patch).then(function () { setStatus("#d-status", "Saved " + nice(date) + ".", "ok"); renderLog(); })
        .catch(function () { setStatus("#d-status", "Not saved. Check your connection and try again.", "bad"); })
        .then(function () { enableForms(); });
    });

    $("#l-form").addEventListener("submit", function (e) {
      e.preventDefault();
      var move = sel.value === "__other" ? $("#l-other").value.trim() : sel.value;
      var reps = $("#l-reps").value.trim(), w = readNum("#l-weight", 0, 1000, "Weight"), date = $("#l-date").value;
      if (!move) { setStatus("#l-status", "Name the lift.", "bad"); return; }
      if (w.error) { setStatus("#l-status", w.error, "bad"); return; }
      if (!/^\d{1,3}(\s*,\s*\d{1,3})*$/.test(reps)) { setStatus("#l-status", "Write reps per set like 6,6,6,5.", "bad"); return; }
      var body = { date: date, move: move.slice(0, 80), reps: reps.replace(/\s+/g, ""), left: $("#l-left").value, ts: Date.now() };
      if (!w.skip) body.weight = w.value;
      var note = $("#l-note").value.trim(); if (note) body.note = note.slice(0, 200);
      $("#l-save").disabled = true; setStatus("#l-status", "Saving…");
      S.db.collection("lifts").add(body).then(function () {
        setStatus("#l-status", "Saved " + body.move + ".", "ok"); $("#l-reps").value = ""; $("#l-note").value = "";
      }).catch(function () { setStatus("#l-status", "Not saved. Check your connection and try again.", "bad"); })
        .then(function () { enableForms(); });
    });

    $("#c-form").addEventListener("submit", function (e) {
      e.preventDefault();
      var date = $("#c-date").value, body = { date: date, updated: new Date().toISOString() }, err = null;
      if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) { setStatus("#c-status", "Pick a date.", "bad"); return; }
      [["#c-walk", "walk", 0, 10, "Walk pain"], ["#c-box", "box", 6, 40, "Box height"], ["#c-sit", "sit", 0, 10, "Sitting pain"],
        ["#c-thigh-a", "thighA", 10, 40, "Thigh size"], ["#c-thigh-o", "thighO", 10, 40, "Thigh size"], ["#c-step", "step", 1, 10, "Run step"]].forEach(function (p) {
        var r = readNum(p[0], p[2], p[3], p[4]);
        if (r.error) err = err || r.error; else if (!r.skip) body[p[1]] = r.value;
      });
      if (err) { setStatus("#c-status", err, "bad"); return; }
      if ($("#c-bridge").value) body.bridge = $("#c-bridge").value;
      if ($("#c-stance").value) body.stance = $("#c-stance").value;
      var note = $("#c-note").value.trim(); if (note) body.note = note.slice(0, 300);
      if (Object.keys(body).length <= 2) { setStatus("#c-status", "Enter at least one result.", "bad"); return; }
      $("#c-save").disabled = true; setStatus("#c-status", "Saving…");
      queue("checks/" + date, function () { return S.db.doc("checks/" + date).set(body); })
        .then(function () { setStatus("#c-status", "Saved the check for " + nice(date) + ".", "ok"); })
        .catch(function () { setStatus("#c-status", "Not saved. Check your connection and try again.", "bad"); })
        .then(function () { enableForms(); });
    });
  }

  function subscribe(db) {
    loadTimer = setTimeout(function () { if (!allReady()) setLog("Can't reach your log yet. It keeps trying. The plan still works.", "bad"); }, 10000);
    db.collection("days").orderBy("date", "desc").limit(90).onSnapshot(function (snap) {
      var map = {}; snap.docs.forEach(function (d) { var x = d.data(); if (x) map[d.id] = x; });
      S.days = map; if (!snap.metadata.fromCache) markReady("days");
      renderLog(); fillDayForm(); loadScorecard();
    }, dbError);
    db.collection("lifts").orderBy("ts", "desc").limit(60).onSnapshot(function (snap) {
      S.lifts = snap.docs.map(function (d) { return { id: d.id, data: d.data() || {} }; });
      if (!snap.metadata.fromCache) markReady("lifts");
      renderLog();
    }, dbError);
    db.collection("checks").orderBy("date", "desc").limit(20).onSnapshot(function (snap) {
      S.checks = snap.docs.map(function (d) { return { id: d.id, data: d.data() || {} }; });
      if (!snap.metadata.fromCache) markReady("checks");
      renderLog();
    }, dbError);
    db.doc("state/plan").onSnapshot(function (snap) {
      var x = snap.exists ? snap.data() : null;
      if (!snap.metadata.fromCache) S.ready.plan = true;
      if (x) {
        if ([1, 2, 3].indexOf(x.phase) >= 0 && x.phase !== phase) { phase = x.phase; lsSet("wr.phase", String(phase)); applyPhase(); }
        if (typeof x.gate0 === "boolean" && x.gate0 !== gate0) {
          gate0 = x.gate0; lsSet("wr.gate0", gate0 ? "1" : "0"); applyGate();
          $("#gate0-call").open = !gate0; $("#redflags").open = !gate0;
        }
      }
    }, dbError);
  }

  function initDb() {
    enableForms();
    if (!window.claude || typeof window.claude.use !== "function") {
      setLog("The log saves when you open this page in Claude. The plan works without it.", "");
      return;
    }
    setLog("Connecting to your log…");
    var slow = setTimeout(function () { if (!S.db) setLog("Still connecting to your log…"); }, 10000);
    window.claude.use("db").then(function (db) {
      clearTimeout(slow);
      if (!db) { setLog("The log is not available in this view. The plan still works.", ""); return; }
      S.db = db; subscribe(db);
    }, function () { clearTimeout(slow); setLog("The log is not available in this view. The plan still works.", ""); });
  }

  // ---------------------------------------------------------------- boot
  (function () { var tw = weekFor(today); if (tw) { var tr = $('.entry[data-week="' + tw.n + '"]'); if (tr) tr.classList.add("is-now"); } })();
  initForms();
  applyGate();
  if (gate0) { $("#gate0-call").open = false; $("#redflags").open = false; }
  // remember which of the two callouts the reader has folded away (a per-reader convenience)
  [["#gate0-call", "wr.g0open"], ["#redflags", "wr.rfopen"]].forEach(function (p) {
    var d = $(p[0]); if (!d) return;
    var v = lsGet(p[1], "");
    if (v === "0") d.open = false; else if (v === "1" && !gate0) d.open = true;
    d.addEventListener("toggle", function () { lsSet(p[1], d.open ? "1" : "0"); });
  });
  applyPhase();
  renderLog();
  showView(currentHash() || "today");
  initDb();
})();
