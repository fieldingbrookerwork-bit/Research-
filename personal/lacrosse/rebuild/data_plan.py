"""Phases, sessions, gates, ladders and tests for the winter rebuild plan.

Session items are tuples: (move id, dose, rest, note, flag). The flag "leg" marks
anything that waits for Gate 0.

Reviewed 14 Dec 2026 by two independent readers (safety, and food and supplement
evidence). Their fixes are folded in.
"""

# ------------------------------------------------------------------ calendar
WEEKS = [
    (14, "2026-12-14", "2026-12-20", "Phase 1", "Rest the leg until Gate 0, then protect and build"),
    (15, "2026-12-21", "2026-12-27", "Phase 1", "Protect and build"),
    (16, "2026-12-28", "2027-01-03", "Light week", "Holidays and the trip"),
    (17, "2027-01-04", "2027-01-10", "Earliest Phase 2", "Leg lifts come back, if the gate is passed"),
    (18, "2027-01-11", "2027-01-17", "Earliest Phase 2", "First jogs and the sled"),
    (19, "2027-01-18", "2027-01-24", "Earliest Phase 2", "Three run days, Nordic and Copenhagen"),
    (20, "2027-01-25", "2027-01-31", "Light week", "Fewer sets. The running ladder carries on."),
    (21, "2027-02-01", "2027-02-07", "Earliest Phase 2", "Running ladder: build-ups, then sprints"),
    (22, "2027-02-08", "2027-02-14", "Earliest Phase 2", "Running ladder: side to side and turning"),
    (23, "2027-02-15", "2027-02-21", "Earliest Phase 2", "Running ladder: lacrosse drills, then the Phase 3 gate"),
    (24, "2027-02-22", "2027-02-28", "Test week", "Upper body tests, body scan, earliest start of Phase 3"),
]

CALENDAR_NOTE = [
    "These are the earliest dates, and they assume the doctor finds a soft tissue problem. Every phase opens on its gate, not on its date.",
    "Honest best case: first jog in mid-January, sprints in early February, cutting in mid-February, full practice in mid-March, first game in late March.",
    "Your doctor or physical therapist can move those dates either way. A joint, bone or growth plate problem is slower, and they set that timeline.",
    "Phase 3 and the practice ladder run on into March. The upper body, food and stick targets are due by 28 Feb whatever the hip does.",
]

START_HERE = [
    "The hip decides how fast your legs come back. Every step opens when you pass a test, not on a date.",
    "First job: Gate 0. Until a doctor has examined the hip, the leg rests.",
    "What you can push hard right now: upper body, stick skills, film, sleep. Fat loss starts when the doctor agrees.",
    "Ask for a physical therapist who works with hips and athletes. Their program replaces the daily hip block and sets every gate.",
    "Tell your school athletic trainer. Give them the doctor's note and this plan.",
    "Your doctor's and therapist's instructions replace what is written here. Where this plan is stricter than they are, stay with the plan and show it to them.",
    "If the doctor finds a growth plate or bone problem, every leg page here stops. Only the upper body, food and sleep pages carry on, and only as the doctor allows.",
    "No club practice, box practice, games or tournaments until the practice ladder in Phase 3 says so. Tell your club coaches this week. You can go and watch. Stand, or sit on a high seat.",
    "If tryouts or the first school practice come before you pass the Phase 3 gate, you don't run in them. Hand the coach the doctor's note and ask to be looked at later.",
    "No testing the hip yourself. The only hip tests are the Sunday check and what the doctor or therapist does.",
]

GATE0 = {
    "title": "Gate 0: no leg work until a doctor has examined the hip, read the X-ray and said yes",
    "why": "You are still growing fast. In a growing athlete, a hip problem has to be checked for a growth plate or bone problem before the leg is loaded. An X-ray is the first step. A clean X-ray does not rule out everything: some bone problems only show on an MRI. The doctor decides if you need one.",
    "do": [
        "See a sports medicine doctor or an orthopedic clinic in the next day or two. Orthopedic urgent care clinics take walk-ins and X-ray the same day. Go with a parent and take this page.",
        "Ask for two views: a front view of the pelvis and a frog-leg side view of both hips. Say it is a growth plate check. If the frog-leg position hurts, say so and don't force it.",
        "Show the doctor the Phase 1 leg list below. Ask: which of these can I do now? Do I need an MRI? Should I be on crutches until we know? Can I have a referral to a physical therapist who works with hips?",
        "Gate 0 is passed when three things are true: a sports medicine or orthopedic doctor has examined you, the X-ray has been read, and the doctor has said yes to the Phase 1 leg list. If an MRI is ordered, Gate 0 stays shut until it is read.",
    ],
    "rest_title": "Until Gate 0 is passed, rest the leg",
    "rest": [
        "No daily hip block, no Sunday hip check, no leg work of any kind.",
        "No running, no jumping, no PE class, no team warm-up.",
        "Walk only what the day needs. No walks for exercise. If you limp or walking hurts, stop and get seen that day.",
        "Upper body lifts only: lying, seated, hanging or chest supported. Light arm work on your feet is fine. Nothing heavy while standing. Bench with feet flat and no leg push.",
        "Core: front plank and Pallof press. Side plank with the good side down only.",
        "Wall ball with quiet feet. Skip the hard passes.",
        "If the doctor's office says gentle holds are fine before the visit, do only the bridge hold, heel dig hold and side-lying hold, at 0 to 1 out of 10.",
    ],
    "leg_list_title": "The Phase 1 leg list to show the doctor",
    "leg_list": [
        "Leg extension machine and lying leg curl machine, moderate weight.",
        "Hip thrust from the floor, and single-leg bridges.",
        "Calf raises and shin raises.",
        "The daily hip block: bridge hold, heel dig hold, side-lying leg lift holds and lifts, an inner thigh squeeze, a heel slide for the abs.",
        "Holding a heavy dumbbell at one side while standing. Kneeling med ball chest passes.",
        "Walking, building from 10 minutes to 30.",
    ],
    "tell": [
        "When it started and what you were doing.",
        "What hurts and the pain number: sprinting, turning, deep bending, walking.",
        "Anything the hip does that feels wrong: snapping, catching, slipping, giving way.",
        "Any pain in the thigh or knee on that side.",
        "Any pain at rest or at night.",
        "How far you can squat before it stops you.",
        "The training and games in the two weeks before it got worse.",
        "What the athletic trainer found at the tournament.",
        "That you have grown more than an inch in the last few months.",
        "That no X-ray or scan has been done yet.",
        "Every supplement you take, creatine included.",
    ],
}

RED_FLAGS_TITLE = "Emergency room or orthopedic urgent care the same day if any of these happen"
RED_FLAGS_NOTE = "Don't walk on it. Get a ride to the door. Don't wait for the appointment."
RED_FLAGS = [
    "You can't put weight on the leg, you start limping, or walking hurts more each day.",
    "Pain when you are resting, or pain that wakes you at night.",
    "A sudden sharp pain with a pop, or you can't lift the leg.",
    "The leg turns outward by itself, the hip locks, or the leg gives way.",
    "New pain in the thigh or knee on that side with no knee injury.",
    "Fever or feeling ill with the hip pain.",
    "Numbness or weakness down the leg, or any trouble with bladder or bowels.",
    "Pain or swelling in a testicle, or sudden groin pain with nausea. Emergency room, right away.",
]

RULES = [
    ("Pain limit", "Until the doctor has named the problem: 0 to 1 out of 10 at the hip. More than that, stop that exercise. After that, your doctor or therapist sets the number. If they give none, use 2 out of 10. Any sharp pain: stop."),
    ("Slipping", "If the hip slips, catches, clunks or gives way, stop that exercise for the day, even if nothing hurts. Write it in the log."),
    ("Next morning", "If the hip is worse than the morning before: drop the newest thing you added and all loaded leg work for 2 to 3 days. Keep only the holds that are pain free."),
    ("Call the doctor", "Worse two mornings in a row. Worse three mornings in one week. No better on the Sunday check for two weeks. Any red flag."),
    ("No failure", "Stop every set with 1 to 3 reps left. No maxing outside test weeks. No leg maxing at all in this block."),
    ("Log", "Log every set: weight, reps for each set, reps left on the last set. No log, no weight increase."),
    ("Adding weight", "Upper body: when every set hits the top of its rep range with at least 1 rep left, go up next time. 5 lb on barbells, 5 lb per hand on dumbbells. Leg lifts follow their own Progress line. Where two numbers disagree, use the smaller."),
    ("No self-testing", "Don't test the squat or the hip between Sunday checks. Each test irritates it."),
    ("Doctor first", "Food, supplement and training changes go past your doctor at this week's visit."),
]

TARGETS = [
    ("Body weight", "Once the doctor agrees to a cut: weekly average down 0.5 to 1 lb a week. About 222 to 227 by 28 Feb, from 232."),
    ("Waist", "Down 1 to 2 inches at the navel."),
    ("Body fat", "From about 25% to about 21 to 23%. Ten weeks at a safe rate takes off about 5 to 10 lb, most of it fat if you lift and eat your protein. Not 25. The rest comes off over the summer."),
    ("Bench, incline, chin-ups", "Working weights up 10 to 15%. Chin-ups up 3 reps, or 25 lb added."),
    ("Legs, best case", "If Phase 2 opens in early January: box squat for 4 x 5 at 100 to 150 lb at the depth your therapist sets, trap bar deadlift from blocks for 4 x 5 at about 245 to 285, hip strength within 10% side to side."),
    ("Running, best case", "Sprints by early February, cutting by mid-February, full practice by mid-March."),
    ("Thigh size", "Affected thigh back to within half an inch of the other."),
    ("Stick", "300 wall ball touches a day, both hands."),
]

TARGET_NOTE = ("Earlier I told you the squat could be back to 4 x 5 at 265 by the end of February, and that the goal was full speed "
               "for the start of the season. Both were too optimistic. A squat that restarts from bodyweight in January and climbs "
               "10 to 20 lb a session lands at 100 to 150 lb, and the running ladder takes about six weeks from the first jog. "
               "The big leg numbers come in the summer block, before the club season that coaches watch most.")

# ------------------------------------------------------------------ shared blocks
HIP_BLOCK = [
    ("bridge_hold", "3 x 30 s", "20 to 30 s", "", "leg"),
    ("heel_dig", "3 x 30 s, affected side", "20 to 30 s", "", "leg"),
    ("abd_hold", "3 x 30 s, affected side", "20 to 30 s", "", "leg"),
    ("abd_lift", "2 x 15, affected side only", "30 s", "", "leg"),
    ("add_squeeze", "5 x 10 s", "10 s", "", "leg"),
    ("dead_bug", "2 x 8 each side", "30 s", "Level 1 only", "leg"),
]
HIP_BLOCK_NAME = "Daily hip block, about 15 min"

ACTIVATION = [
    ("bridge_hold", "2 x 30 s", "20 s", "", ""),
    ("abd_lift", "2 x 15, affected side", "20 s", "", ""),
    ("add_squeeze", "3 x 10 s", "10 s", "", ""),
    ("band_walk", "2 x 15 each way", "30 s", "", ""),
]
ACTIVATION_NAME = "Activation, about 10 min"

TEAM_WARMUP_SWAP = [
    ("pull_apart", "2 x 15", "", "Instead of the team warm-up", ""),
    ("pushup", "2 x 10", "", "", ""),
    ("scap_pullup", "x 8", "", "", ""),
]

CORE_SWAP = [
    ("pallof", "2 x 10 each side", "30 s", "Core swap for the ab finisher", ""),
    ("side_plank", "2 x 30 s each side", "30 s", "Before Gate 0: good side down only", ""),
    ("front_plank", "2 x 30 s", "30 s", "", ""),
]

UPPER_HEAVY = [
    ("upper_warm", "6 min", "", "", ""),
    ("paused_bench", "4 x 4", "3 min", "1 s pause, 2 reps left", ""),
    ("weighted_chin", "4 x 4 to 6", "2 to 3 min", "", ""),
    ("db_bench", "3 x 8 to 10", "2 min", "", ""),
    ("cs_bar_row", "3 x 6 to 8", "2 min", "", ""),
    ("landmine", "3 x 6 to 8 each arm", "90 s", "", "leg"),
    ("pushdown", "3 x 10 to 12", "60 s", "Alternate with the rear delt fly", ""),
    ("rear_delt_fly", "3 x 15", "60 s", "", ""),
    ("dead_hang", "3 x 30 to 45 s", "60 s", "", ""),
    ("neck", "2 x 10 s each direction", "", "", ""),
]

PULL_ARMS = [
    ("pull_apart", "2 x 15", "", "Warm-up", ""),
    ("scap_pullup", "x 8", "", "Warm-up", ""),
    ("chinup", "4 x 6 to 8", "2 min", "Each set 1 to 2 reps short of failure", ""),
    ("cs_db_row", "4 x 10 to 12", "90 s", "", ""),
    ("sa_pulldown", "3 x 12 to 15", "60 s", "", ""),
    ("face_pull", "3 x 15", "60 s", "", ""),
    ("db_curl", "3 x 10 to 12", "60 s", "", ""),
    ("hammer_curl", "2 x 12 to 15", "60 s", "", ""),
    ("lat_raise", "3 x 12 to 15", "60 s", "", ""),
]

ARMS_ACCESSORY = [
    ("pushdown", "3 x 10 to 12", "60 s", "", ""),
    ("oh_tri", "2 x 12 to 15", "60 s", "", ""),
    ("rear_delt_fly", "3 x 15", "60 s", "", ""),
    ("wrist_curl", "2 x 15 each way", "45 s", "", ""),
    ("plate_pinch", "3 x 30 s each hand", "45 s", "", ""),
]

UPPER_MOBILITY = [
    ("doorway_pec", "2 x 30 s each side", "", "", ""),
    ("lat_stretch", "2 x 30 s each side", "", "Seated", ""),
    ("cross_body", "30 s each side", "", "", ""),
    ("tspine_roller", "5 reps at 3 or 4 spots", "", "", ""),
    ("foam_roll", "60 s each area", "", "Before Gate 0: upper back and lats only", ""),
    ("forearm_stretch", "30 s each way, each arm", "", "", ""),
    ("neck_stretch", "30 s each side", "", "", ""),
    ("calf_wall", "2 x 30 s each side", "", "", "leg"),
]

DAILY = {
    1: [
        "Before Gate 0: rest the leg. No hip block and no walks for exercise.",
        "After Gate 0: the daily hip block, about 15 minutes. Heat on the front of the hip first. Walking: this week's time. The build-up is under Walking on the Moves tab.",
        "Wall ball, 15 minutes, standing still.",
        "Eat to the food target. About 40 g of protein at each of 5 meals.",
        "Nine hours of sleep, same wake time every day.",
        "Weigh in every morning after the bathroom, before eating.",
    ],
    2: [
        "Activation, about 10 minutes, before every session. The full hip block on Sunday.",
        "Wall ball, 15 minutes.",
        "Eat to the food target. About 40 g of protein at each of 5 meals.",
        "Nine hours of sleep, same wake time every day.",
        "Weigh in every morning after the bathroom, before eating.",
    ],
    3: [
        "Activation before field work and lifts.",
        "Wall ball, 15 minutes.",
        "Eat to the food target. About 40 g of protein at each of 5 meals.",
        "Nine hours of sleep, same wake time every day.",
        "Weigh in every morning after the bathroom, before eating.",
    ],
}

COACH_SCRIPT = ("Say this to your strength coach: I'm on hip restrictions until my doctor clears me. Until I have seen the doctor I am doing "
                "upper body only. After that, can I swap squats, deadlifts and lunges for leg machines? I skip the team warm-up, the running "
                "and the ab finisher until I am cleared.")

# ------------------------------------------------------------------ phases
PHASES = [
    {
        "id": 1,
        "name": "Phase 1: protect and build",
        "when": "Now, and until the Phase 2 gate is passed. Not before 4 Jan.",
        "goal": "Find out what the hip problem is, calm it down, and build your upper body as hard as you can recover from. Once Gate 0 is passed, keep your thighs with machines that don't load the hip in a deep bend.",
        "week": "Four upper body days, three hip-safe leg days once Gate 0 is passed, three conditioning days without running.",
        "stages": [
            "Before Gate 0: upper body, front plank, Pallof press and wall ball only. Every item marked after Gate 0 waits.",
            "After Gate 0: add the daily hip block, the leg machines and the walking build-up.",
            "Arm bike: start at half. Week 14 is 10 to 12 minutes steady and 6 hard rounds on Thursday. Add 2 to 3 minutes or 1 round a week. A shoulder or elbow ache that lasts into the next day means drop one arm bike day.",
        ],
        "changed": "What changed from the first version I sent you: all leg work, the hip block included, now waits for a doctor's exam. Tuesday is pulling and arms only, because benching Monday, Tuesday and Wednesday in a row would not let your chest and shoulders recover. The dumbbell bench moved to Saturday and the leg machines moved from Saturday to Friday. The hip block is shorter: the first version took 30 minutes, not 12.",
        "days": {
            "mon": {
                "title": "Team lift with hip-safe swaps",
                "load": "UPPER + LEG MACHINES",
                "when": "6:30 PM team lift",
                "morning": "Weigh in. Measure your waist at the navel.",
                "blocks": [
                    (HIP_BLOCK_NAME, "Any time. Before the lift is best.", HIP_BLOCK),
                    ("Team lift, 6:30 PM", "Skip the team warm-up. Do these three while the team warms up, then this order.", TEAM_WARMUP_SWAP + [
                        ("bench", "4 x 6", "2 to 3 min", "As written. Week 14 finds your start weight: start at 150 and add 10 lb each set. Stop adding at the first set that slows down. No fifth set", ""),
                        ("leg_curl", "4 x 8", "90 s", "Replaces the deadlift", "leg"),
                        ("hip_thrust", "3 x 10", "2 min", "Replaces the deadlift. From the floor", "leg"),
                        ("leg_ext", "3 x 12", "75 s", "Replaces the Bulgarian split squat", "leg"),
                        ("cs_db_row", "3 x 8", "90 s", "Replaces the one-arm row", ""),
                        ("sl_bridge", "3 x 12 each side", "45 s", "Replaces the dumbbell RDL", "leg"),
                        ("add_squeeze", "5 x 10 s", "10 s", "Replaces the lateral lunge", "leg"),
                        ("calf_stand", "3 x 12 to 15", "60 s", "As written", "leg"),
                    ] + CORE_SWAP),
                    ("Any time", "", [("wall_ball", "15 min", "", "", "")]),
                ],
                "notes": [
                    COACH_SCRIPT,
                    "Before Gate 0 this session is short: the three warm-up moves, the bench, the row and the core swap. That is right. Don't fill the gap with extra pressing.",
                    "In the ab finisher, skip leg raises, sit-ups, V-ups, flutter kicks, bicycle crunches and mountain climbers.",
                ],
            },
            "tue": {
                "title": "Pull and arms",
                "load": "UPPER PULL",
                "when": "After school, about 70 min",
                "morning": "Weigh in.",
                "blocks": [
                    (HIP_BLOCK_NAME, "", HIP_BLOCK),
                    ("Gym, after school", "", PULL_ARMS + [("ube_steady", "10 to 12 min in week 14", "", "Steady, 6 out of 10. Add 2 to 3 min a week up to 20", "")]),
                    ("Any time", "", [("wall_ball", "15 min", "", "", "")]),
                ],
                "notes": [
                    "No pressing today. Your chest and shoulders rest between Monday's bench and Wednesday's incline.",
                    "No club or box practice until the practice ladder says so. If the team wants you there, go and stand. Don't sit on a low bench for long.",
                ],
            },
            "wed": {
                "title": "Team lift with hip-safe swaps",
                "load": "UPPER + LEG MACHINES",
                "when": "6:30 PM team lift",
                "morning": "Weigh in.",
                "blocks": [
                    (HIP_BLOCK_NAME, "", HIP_BLOCK),
                    ("Team lift, 6:30 PM", "Skip the team warm-up. Do these three while the team warms up, then this order.", TEAM_WARMUP_SWAP + [
                        ("leg_ext", "4 x 10", "90 s", "Replaces the back squat", "leg"),
                        ("incline", "3 x 8", "2 to 3 min", "As written. Week 14: start at 120 and add 10 lb each set. Stop adding at the first set that slows down", ""),
                        ("sl_bridge", "3 x 12 each side", "45 s", "Replaces the walking lunge", "leg"),
                        ("cs_db_row", "3 x 8", "90 s", "Replaces the bent-over row", ""),
                        ("db_shoulder_press", "3 x 8", "2 min", "As written, seated", ""),
                        ("suitcase_hold", "3 x 30 s each side", "45 s", "Replaces the farmer carry", "leg"),
                        ("leg_curl", "3 x 10", "75 s", "As written", "leg"),
                        ("lat_raise", "3 x 10 to 12", "60 s", "As written", ""),
                    ] + CORE_SWAP),
                    ("Any time", "", [("wall_ball", "15 min", "", "", "")]),
                ],
                "notes": [
                    "Before Gate 0 this session is short: the three warm-up moves, the incline, the row, the shoulder press, the lateral raise and the core swap. Don't fill the gap with extra pressing.",
                    "No Nordic or Copenhagen after the lift in Phase 1.",
                ],
            },
            "thu": {
                "title": "Engine, arms and core",
                "load": "CONDITIONING",
                "when": "After school, about 70 min",
                "morning": "Weigh in.",
                "blocks": [
                    (HIP_BLOCK_NAME, "", HIP_BLOCK),
                    ("Gym, after school", "", [("ube_intervals", "6 hard rounds in week 14", "", "Add 1 round a week up to 10", "")] + ARMS_ACCESSORY + [
                        ("pallof", "3 x 10 each side", "30 s", "", ""),
                        ("side_plank", "3 x 30 to 40 s each side", "30 s", "Before Gate 0: good side down only", ""),
                        ("front_plank", "3 x 40 s", "30 s", "", ""),
                    ]),
                    ("Upper body mobility, about 15 min", "", UPPER_MOBILITY),
                    ("Evening", "", [("wall_ball", "15 min", "", "", ""), ("film", "20 min", "", "", "")]),
                ],
                "notes": [],
            },
            "fri": {
                "title": "Hip-safe legs, power and engine",
                "load": "LEG MACHINES + CONDITIONING",
                "when": "After school, about 70 min. Replaces team conditioning.",
                "morning": "Weigh in.",
                "blocks": [
                    (HIP_BLOCK_NAME, "", HIP_BLOCK),
                    ("Gym, after school", "", [
                        ("hip_thrust", "4 x 8", "2 min", "From the floor. A little heavier than Monday", "leg"),
                        ("leg_curl_1", "3 x 8 each side", "60 s", "Affected side first", "leg"),
                        ("leg_ext_1", "3 x 10 each side", "60 s", "Affected side first", "leg"),
                        ("calf_bent", "3 x 15", "60 s", "", "leg"),
                        ("calf_single", "2 x 12 each side", "45 s", "", "leg"),
                        ("tib_raise", "3 x 15", "45 s", "", "leg"),
                        ("mb_chest_tk", "4 x 5", "45 s", "Full effort every rep", "leg"),
                        ("ube_steady", "15 to 20 min", "", "Easy, 5 out of 10. Or the swim with a pull buoy", ""),
                    ]),
                    ("Stick, 20 min", "", [("wall_ball", "15 min", "", "", ""), ("poke_check", "3 x 20", "30 s", "", "")]),
                ],
                "notes": [
                    "You can't do team conditioning while you can't run. Tell your coach this session replaces it.",
                    "Before Gate 0 this day is the arm bike and the stick work only.",
                ],
            },
            "sat": {
                "title": "Upper heavy",
                "load": "UPPER STRENGTH",
                "when": "Any time, about 80 min",
                "morning": "Weigh in.",
                "blocks": [
                    (HIP_BLOCK_NAME, "", HIP_BLOCK),
                    ("Gym", "", UPPER_HEAVY),
                    ("Any time", "", [("wall_ball", "15 min", "", "", ""), ("film", "20 min", "", "", "")]),
                ],
                "notes": [
                    "This is your heaviest pressing and pulling of the week. Come in fed and rested.",
                    "Before Gate 0, do the seated dumbbell shoulder press in place of the landmine press.",
                ],
            },
            "sun": {
                "title": "Off, weekly check",
                "load": "OFF",
                "when": "Morning check, then rest",
                "morning": "Weigh in. Measure your waist and both thighs.",
                "blocks": [
                    (HIP_BLOCK_NAME, "", HIP_BLOCK),
                    ("Easy", "", [("walk", "This week's time", "", "Tap for the build-up", "leg"), ("prone_lie", "3 to 5 min", "", "", "leg")]),
                ],
                "notes": [
                    "Before Gate 0: weigh in and measure only. No hip check.",
                    "After Gate 0: do the Sunday hip check on the Tests tab.",
                    "Send me your numbers, and show a parent: 7-day average weight, waist, thigh size, lift log, hip check.",
                    "Cook protein for the week. Nine hours of sleep.",
                ],
            },
        },
    },
    {
        "id": 2,
        "name": "Phase 2: legs come back",
        "when": "4 Jan at the earliest. Starts only when all six gate items are true. It lasts as long as the running ladder takes: six to seven weeks is normal.",
        "goal": "Load the legs again with lifts that are easy on the hip, then climb the running ladder one step at a time.",
        "week": "Three leg days and four upper body days. Running is added in stages.",
        "stages": [
            "Week 1 of Phase 2: lifts only. Monday and Wednesday team lifts and Friday legs without the sled. Walks, no running. No Nordic or Copenhagen yet.",
            "Week 2: add the running ladder from step 2 on Tuesday and Saturday. Add the sled on Friday.",
            "Week 3 on: run Tuesday, Thursday and Saturday. Add the Nordic and Copenhagen on Saturday after the upper lift, so your day off follows them.",
            "From running step 5: run after school on Monday and Wednesday, before the team lifts, and on Saturday morning. Tuesday and Thursday then have no leg work.",
            "Change one thing at a time. In a week when a box or block comes down, the weight stays the same.",
        ],
        "changed": "",
        "days": {
            "mon": {
                "title": "Team lift, rebuilt",
                "load": "LOWER + UPPER",
                "when": "6:30 PM team lift",
                "morning": "Weigh in. Measure your waist at the navel.",
                "blocks": [
                    ("Running ladder, after school", "Only once you are on step 5 or higher. Before that, no running today.", [("run_step", "Today's step", "", "", "")]),
                    (ACTIVATION_NAME, "Before the lift.", ACTIVATION),
                    ("Team lift, 6:30 PM", "Team warm-up: only the parts your therapist has cleared. No knee hugs, deep lunges, leg swings or hip stretches.", [
                        ("trap_dl", "4 x 5", "2 to 3 min", "Replaces the barbell deadlift for now. From blocks, high handles", ""),
                        ("bench", "4 x 6", "2 to 3 min", "As written", ""),
                        ("split_squat", "3 x 6 each leg", "90 s", "Replaces the Bulgarian split squat. Pads under the back knee", ""),
                        ("one_arm_row", "3 x 8 each arm", "60 s", "As written, standing", ""),
                        ("db_rdl", "3 x 8", "90 s", "As written, to a pain-free depth", ""),
                        ("lat_step_down", "3 x 6 each side", "60 s", "Replaces the lateral lunge", ""),
                        ("calf_stand", "3 x 12 to 15", "60 s", "As written", ""),
                        ("pallof", "2 x 10 each side", "30 s", "Core swap for the ab finisher", ""),
                        ("side_plank", "2 x 8 each side with the top leg lift", "30 s", "", ""),
                        ("front_plank", "2 x 40 s", "30 s", "", ""),
                    ]),
                    ("Any time", "", [("wall_ball", "15 min", "", "", "")]),
                ],
                "notes": ["Week 1 of Phase 2 finds your start weights. Every leg lift stops with 4 or more reps left that week."],
            },
            "tue": {
                "title": "Pull and arms, and the first run steps",
                "load": "UPPER PULL + RUN",
                "when": "After school, about 80 min",
                "morning": "Weigh in.",
                "blocks": [
                    ("Running ladder", "From week 2 of Phase 2, until you reach step 5. Do the activation first.", [("run_step", "Today's step", "", "", "")]),
                    ("Gym", "", PULL_ARMS),
                    ("Any time", "", [("wall_ball", "15 min", "", "", "")]),
                ],
                "notes": ["Once you are on running step 5, this day has no leg work: just the pull and arms session."],
            },
            "wed": {
                "title": "Team lift, rebuilt",
                "load": "LOWER + UPPER",
                "when": "6:30 PM team lift",
                "morning": "Weigh in.",
                "blocks": [
                    ("Running ladder, after school", "Only once you are on step 5 or higher. Before that, no running today.", [("run_step", "Today's step", "", "", "")]),
                    (ACTIVATION_NAME, "Before the lift.", ACTIVATION),
                    ("Team lift, 6:30 PM", "Team warm-up: only the parts your therapist has cleared.", [
                        ("box_squat", "4 x 5", "2 to 3 min", "Replaces the back squat. Depth set by your therapist", ""),
                        ("incline", "3 x 8", "2 to 3 min", "As written", ""),
                        ("step_up", "3 x 8 each leg", "75 s", "Replaces the walking lunge", ""),
                        ("cs_db_row", "3 x 8", "90 s", "Or the bent-over row once your therapist clears holding the hinge", ""),
                        ("db_shoulder_press", "3 x 8", "2 min", "As written", ""),
                        ("farmer_carry", "3 x 30 yd", "60 s", "Back in when walking with weight is pain free", ""),
                        ("leg_curl", "3 x 10", "75 s", "As written, light to moderate", ""),
                        ("lat_raise", "3 x 10 to 12", "60 s", "As written", ""),
                        ("pallof", "2 x 10 each side", "30 s", "Core swap for the ab finisher", ""),
                        ("side_plank", "2 x 30 s each side", "30 s", "", ""),
                        ("front_plank", "2 x 30 s", "30 s", "", ""),
                    ]),
                ],
                "notes": [],
            },
            "thu": {
                "title": "Low day",
                "load": "LOW",
                "when": "After school, about 60 min",
                "morning": "Weigh in.",
                "blocks": [
                    ("Running ladder", "From week 3 of Phase 2, until you reach step 5. Do the activation first.", [("run_step", "Today's step", "", "", "")]),
                    ("Gym", "", [
                        ("calf_bent", "3 x 12", "60 s", "", ""),
                        ("tib_raise", "3 x 15", "45 s", "", ""),
                        ("hip_hike", "3 x 12 each side", "30 s", "", ""),
                        ("pallof", "3 x 10 each side", "30 s", "", ""),
                        ("side_plank", "3 x 8 each side with the top leg lift", "30 s", "", ""),
                    ] + ARMS_ACCESSORY),
                    ("Evening", "", [("wall_ball", "15 min", "", "Moving your feet once shuffles are cleared", ""), ("film", "20 min", "", "", "")]),
                ],
                "notes": ["Once you are on running step 5, there is no running today."],
            },
            "fri": {
                "title": "Legs, sled and power",
                "load": "LOWER",
                "when": "After school, about 70 min. Team conditioning comes back in Phase 3.",
                "morning": "Weigh in.",
                "blocks": [
                    (ACTIVATION_NAME, "", ACTIVATION),
                    ("Gym", "", [
                        ("hip_thrust", "3 x 8", "2 min", "Bench version, top half only, if your therapist agrees", ""),
                        ("leg_curl_1", "3 x 8 each side", "60 s", "Affected side first", ""),
                        ("leg_ext_1", "3 x 10 each side", "60 s", "Affected side first", ""),
                        ("sled_back", "4 x 20 yd", "60 s", "From week 2 of Phase 2", ""),
                        ("sled_march", "4 x 15 yd", "60 s", "From week 2 of Phase 2. Light", ""),
                        ("calf_single", "3 x 12 each side", "45 s", "", ""),
                        ("tib_raise", "3 x 15", "45 s", "", ""),
                        ("mb_chest_stand", "4 x 5", "45 s", "", ""),
                        ("ube_steady", "20 min", "", "", ""),
                    ]),
                    ("Any time", "", [("wall_ball", "15 min", "", "", ""), ("poke_check", "3 x 20", "30 s", "", "")]),
                ],
                "notes": [],
            },
            "sat": {
                "title": "Run step and upper heavy",
                "load": "RUN + UPPER STRENGTH",
                "when": "Run in the morning, lift later",
                "morning": "Weigh in.",
                "blocks": [
                    ("Running ladder, morning", "From week 2 of Phase 2. Do the activation first.", [("run_step", "Today's step", "", "", "")]),
                    ("Gym, later", "", [i[:4] + ("",) for i in UPPER_HEAVY]),
                    ("After the lift, from week 3 of Phase 2", "", [
                        ("nordic", "2 x 5, building to 3 x 5", "90 s", "", ""),
                        ("copenhagen", "2 x 6 each side, building to 3 x 8", "45 s", "Short version", ""),
                    ]),
                    ("Any time", "", [("wall_ball", "15 min", "", "", ""), ("film", "20 min", "", "", "")]),
                ],
                "notes": [],
            },
            "sun": {
                "title": "Off, weekly check",
                "load": "OFF",
                "when": "Morning check, then rest",
                "morning": "Weigh in. Then the Sunday hip check and measurements.",
                "blocks": [
                    (HIP_BLOCK_NAME, "The full block on your day off.", [i[:4] + ("",) for i in HIP_BLOCK]),
                    ("Easy", "", [("walk", "20 to 30 min", "", "", "")]),
                ],
                "notes": [
                    "Send me your numbers, and show a parent: 7-day average weight, waist, thigh size, lift log, hip check, running step.",
                    "Cook protein for the week. Nine hours of sleep.",
                ],
            },
        },
    },
    {
        "id": 3,
        "name": "Phase 3: speed and lacrosse",
        "when": "Mid-February at the earliest, more likely late February. Starts only when the Phase 3 gate is passed.",
        "goal": "Turn the strength into speed, bring back change of direction and contact, and work up the practice ladder to games.",
        "week": "Your normal week returns in stages: speed Monday and Wednesday, team lifts, team Friday, upper heavy Saturday.",
        "stages": [
            "Week 1 of Phase 3 is a half week: half the sets of every jump and field drill. Broad jumps at about 70% of your best, landing no deeper than a half squat. Deceleration: 10 yard run-in at 80%, stop in 5 steps. No team conditioning and no Saturday box squat yet.",
            "Week 2: three quarters of the sets. Broad jumps at 85%. 15 yard run-in, stop in 4 steps. Team conditioning returns at two thirds of the reps. The Saturday box squat returns.",
            "Week 3: as written.",
            "The practice ladder runs alongside: one stage a week, each after a clean week at the stage before.",
            "When high school practice starts, it replaces the after-school field work. Keep the team lifts.",
        ],
        "changed": "",
        "days": {
            "mon": {
                "title": "Jumps, change of direction, team lift",
                "load": "HIGH",
                "when": "3:15 PM field, 6:30 PM team lift",
                "morning": "Weigh in. Measure your waist at the navel.",
                "blocks": [
                    ("Field, after school, about 45 min", "Week 1 of Phase 3: half the sets. Week 2: three quarters.", [
                        ("speed_warmup", "12 min", "", "", ""),
                        ("pogo", "3 x 10", "30 s", "", ""),
                        ("snap_down", "2 x 5", "30 s", "", ""),
                        ("broad_jump", "4 x 3", "60 s", "70% in week 1, 85% in week 2", ""),
                        ("skater", "3 x 5 each side", "90 s", "", ""),
                        ("decel", "20 yd x 4", "60 s", "Shorter run-in and more steps in weeks 1 and 2", ""),
                        ("shuffle_sprint", "x 4 each side", "45 s", "", ""),
                        ("drop_recover", "x 4 each side", "45 s", "", ""),
                        ("approach", "4 each side", "45 s", "Game speed", ""),
                        ("mirror", "6 s x 6", "45 s", "", ""),
                    ]),
                    ("Team lift, 6:30 PM", "As written wherever your therapist has cleared it.", [
                        ("trap_dl", "4 x 5", "2 to 3 min", "The barbell deadlift returns when your therapist says so", ""),
                        ("bench", "4 x 6", "2 to 3 min", "As written", ""),
                        ("split_squat", "3 x 6 each leg", "90 s", "Back foot on a bench only when your therapist says so", ""),
                        ("one_arm_row", "3 x 8 each arm", "60 s", "As written", ""),
                        ("db_rdl", "3 x 8", "90 s", "As written", ""),
                        ("lat_step_down", "3 x 6 each side", "60 s", "Or a shallow lateral lunge once your therapist clears it", ""),
                        ("calf_stand", "3 x 12 to 15", "60 s", "As written", ""),
                        ("team_abs", "As written once your therapist clears it", "", "", ""),
                    ]),
                ],
                "notes": [],
            },
            "tue": {
                "title": "Club practice, on the practice ladder",
                "load": "CLUB",
                "when": "7:00 PM practice",
                "morning": "Weigh in.",
                "blocks": [
                    ("Practice", "", [("practice_step", "Your current stage", "", "", "")]),
                    ("Gym, after school, only at practice stage 1 or 2", "At stage 3 or 4, do nothing before practice and move this to Thursday.", PULL_ARMS),
                ],
                "notes": ["At stage 3 or 4, use your normal Tuesday: eat, rest, warm up, practice, recover."],
            },
            "wed": {
                "title": "Acceleration, team lift, prehab",
                "load": "HIGH",
                "when": "3:15 PM field, 6:30 PM team lift",
                "morning": "Weigh in.",
                "blocks": [
                    ("Field, after school, about 35 min", "Week 1 of Phase 3: half the sets. Week 2: three quarters.", [
                        ("speed_warmup", "12 min", "", "", ""),
                        ("falling_start", "10 yd x 3", "2 min", "", ""),
                        ("breakdown_start", "20 yd x 3", "3 min", "", ""),
                        ("fly10", "x 3", "3 min", "Only after two weeks of pain-free sprints at 95%", ""),
                    ]),
                    ("Team lift, 6:30 PM", "", [
                        ("box_squat", "4 x 5", "2 to 3 min", "Or the back squat, to the depth your therapist sets", ""),
                        ("incline", "3 x 8", "2 to 3 min", "As written", ""),
                        ("rev_lunge", "3 x 8 each leg", "75 s", "Replaces the walking lunge until your therapist clears it", ""),
                        ("cs_db_row", "3 x 8", "90 s", "Or the bent-over row", ""),
                        ("db_shoulder_press", "3 x 8", "2 min", "As written", ""),
                        ("farmer_carry", "3 x 30 yd", "60 s", "As written", ""),
                        ("leg_curl", "3 x 10", "75 s", "As written, light to moderate", ""),
                        ("lat_raise", "3 x 10 to 12", "60 s", "As written", ""),
                        ("team_abs", "As written once your therapist clears it", "", "", ""),
                    ]),
                    ("Right after the lift, 10 min", "", [
                        ("nordic", "3 x 6", "90 s", "", ""),
                        ("copenhagen", "3 x 8 to 10 each side", "45 s", "Long version once the short one is easy", ""),
                    ]),
                ],
                "notes": [],
            },
            "thu": {
                "title": "Low day",
                "load": "LOW",
                "when": "After school, about 50 min. Nothing above 70%.",
                "morning": "Weigh in.",
                "blocks": [
                    ("Gym or field", "", [
                        ("calf_bent", "3 x 12", "60 s", "", ""),
                        ("tib_raise", "3 x 15", "45 s", "", ""),
                        ("pallof", "3 x 10 each side", "30 s", "", ""),
                        ("side_plank", "3 x 8 each side with the top leg lift", "30 s", "", ""),
                        ("approach", "6 each side", "30 s", "70% or less", ""),
                        ("shuffle_drop", "2 x 6 each side", "30 s", "70% or less", ""),
                        ("mirror", "2 x 20 s", "45 s", "70% or less", ""),
                        ("wall_ball", "15 min", "", "5 min moving your feet, 10 standing", ""),
                    ]),
                    ("Evening", "", [("film", "20 min", "", "", "")]),
                ],
                "notes": ["If Tuesday's pull and arms work moved here, do it before the footwork."],
            },
            "fri": {
                "title": "Team conditioning",
                "load": "HIGH",
                "when": "After school, as the team writes it",
                "morning": "Weigh in.",
                "blocks": [
                    ("Team session, from week 2 of Phase 3", "", [("team_cond", "As written", "", "", "")]),
                    ("Week 1 of Phase 3 instead", "", [
                        ("speed_warmup", "12 min", "", "", ""),
                        ("sprint20", "4 x 20 yd", "2 min", "95 to 100%", ""),
                        ("easy_runs", "8 x 60 yd", "walk back", "60%", ""),
                    ]),
                ],
                "notes": [],
            },
            "sat": {
                "title": "Upper heavy, second leg day, prehab",
                "load": "STRENGTH",
                "when": "Any time, about 95 min",
                "morning": "Weigh in.",
                "blocks": [
                    ("Gym", "", [i[:4] + ("",) for i in UPPER_HEAVY[:8]] + [
                        ("box_squat", "3 x 3 at 90% of Wednesday", "2 to 3 min", "From week 2 of Phase 3. 2 s pause on the box", ""),
                        ("nordic", "3 x 6", "90 s", "", ""),
                        ("copenhagen", "3 x 8 each side", "45 s", "", ""),
                        ("tib_raise", "3 x 15", "45 s", "", ""),
                        ("neck", "2 x 10 s each direction", "", "", ""),
                    ]),
                    ("Any time", "", [("wall_ball", "15 min", "", "", ""), ("film", "20 min", "", "", "")]),
                ],
                "notes": [],
            },
            "sun": {
                "title": "Off, weekly check",
                "load": "OFF",
                "when": "Morning check, then rest",
                "morning": "Weigh in. Then the Sunday hip check and measurements.",
                "blocks": [
                    ("Easy", "", [("walk", "20 to 30 min", "", "", ""), ("bridge_hold", "2 x 30 s", "", "", ""), ("abd_lift", "2 x 15, affected side", "", "", "")]),
                ],
                "notes": ["Send me your numbers, and show a parent. Nine hours of sleep."],
            },
        },
    },
]

LIGHT_WEEKS = {
    16: {
        "title": "Week 16: holidays and the trip",
        "points": [
            "Daily hip block every day, wherever you are, once Gate 0 is passed.",
            "Two upper body sessions: Tuesday's pull and arms list and Saturday's upper heavy list, each with one set fewer per lift.",
            "No leg machines needed this week.",
            "Walking: this week's time from the build-up under Walking on the Moves tab. Don't add time on icy ground.",
            "Food target stays the same. Protein first at every holiday meal.",
            "Snowboarding: plan not to ride. The rules are on the Recover tab.",
        ],
    },
    20: {
        "title": "Week 20: light week, then upper body tests",
        "points": [
            "Cut the sets on every lift by about 40%: 4 sets become 2 or 3, 3 sets become 2. Same weights.",
            "Running ladder steps carry on as normal.",
            "Saturday: bench 5-rep test and chin-up max.",
            "No new exercises this week.",
        ],
    },
    24: {
        "title": "Week 24: test week",
        "points": [
            "Saturday: bench 5-rep test and chin-up max.",
            "Team lifts: your top set of 5 on the trap bar and box squat is last week's weight plus one jump, with 3 reps left. No leg maxing.",
            "Body scan (DXA) this week, same machine as the January one.",
            "Field tests come at the end of Phase 3, not on this date. If you have finished Phase 3: countermovement jump, broad jump and hop tests on Monday, then 10 yard sprint, 5-10-5 and 3-cone on Thursday.",
        ],
    },
}

# ------------------------------------------------------------------ gates and ladders
GATE1 = {
    "title": "Phase 2 gate: all six must be true",
    "items": [
        "The doctor or physical therapist clears you to start loading your legs.",
        "You can walk 30 minutes with no pain.",
        "A bodyweight box squat to the height your doctor or therapist sets is 2 out of 10 or less.",
        "Single-leg bridge, 15 reps each side, 2 out of 10 or less and equal.",
        "Single-leg stance, 30 seconds each side, with no hip drop and no lean.",
        "No slipping, catching or giving way for 14 days.",
    ],
    "else": "Not all six by 4 Jan: stay in Phase 1 and keep building. Nothing is lost. The upper body, food and stick work carry on at full speed.",
}

GATE2 = {
    "title": "Phase 3 gate: all five must be true",
    "items": [
        "Running ladder clean through step 8: sprints at 95 to 100%, and side to side and turning work at full speed.",
        "Box squat for 4 x 5 at the depth your therapist sets, with 65 lb or more, at 2 out of 10 or less.",
        "Hip strength within 10% side to side, measured by your therapist with a hand-held meter: out to the side, in, forward, back and both turns. The curl and extension check is an extra, not the gate.",
        "10 single-leg hops in place on each leg, and 8 single-leg squats to a box at your box squat height, with the knee in line with the second toe and hips level.",
        "The doctor or physical therapist agrees.",
    ],
    "else": "Not there yet: stay in Phase 2. Playing at 90% in front of coaches cost you more in December than sitting out would have. Do the gate tests on a Sunday or with your therapist.",
}

RETURN_TO_PLAY = [
    "Your doctor or therapist clears you for contact and for games, in writing for the coach.",
    "Full speed sprints, cuts and turn-and-run with no pain.",
    "Hip and leg strength within 10% side to side, measured by your therapist.",
    "Hop tests at 90% or better side to side.",
    "Two full weeks of practice with no symptoms the next morning.",
    "No pain medicine needed to get through practice.",
    "First game back: short shifts. Tell your coach before the game, not during it.",
]

RUN_PRECHECK = [
    "10 lateral step-downs each side with level hips.",
    "15 single-leg calf raises each side.",
    "20 pogo hops.",
    "10 single-leg hops in place each side.",
]

RUN_LADDER = [
    ("Walk 30 minutes, brisk.", "This is one of the Phase 2 gate items."),
    ("10 rounds: jog 1 minute, walk 1 minute.", "Two clean sessions."),
    ("6 rounds: jog 3 minutes, walk 1 minute.", ""),
    ("Jog 15 minutes straight. Next session, 20 minutes.", ""),
    ("Speed warm-up with its build-ups held to 70%, then build-ups 4 x 40 yards at 60, 70, 70 and 80%.", "Two clean sessions."),
    ("Speed warm-up, A march and A skip 2 x 20 yards each with the knee just below hip height, then build-ups 4 x 40 yards at 70, 80, 80 and 90%.", "Two clean sessions."),
    ("Speed warm-up, build-ups, then sprints 3 x 20 yards at 95%, rest 2 minutes. Next session 4 x 20 yards at 95 to 100%. Then 3 x 40 yards at 95 to 100%.", "Three clean sessions."),
    ("Side to side and turning. Shuffle 3 x 10 yards each way at 70%, then 90%. Backpedal 3 x 10 yards. Backpedal, turn and run 3 each way: 60% the first session, 80% the next, full speed the third. Shuffle into drop step 3 each way. Approach and breakdown 4 each side.", "Three clean sessions."),
    ("Lacrosse drills without contact: footwork, clearing passes on the run, mirror drill at 70%. Ground balls standing still, then at a jog. No scooping at speed until your therapist clears deep bending.", ""),
    ("Practice ladder: individual drills, team drills without contact, controlled contact, full practice. One stage a week.", "Two full weeks of clean practice before a game or tournament."),
]

RUN_RULES = [
    "Your therapist sets the pace from the diagnosis. A bone or growth plate problem means a slower ladder than this one.",
    "Before step 2, pass the four checks above, all at 0 to 1 out of 10.",
    "Run every other day. One step per session. Move up only after a session inside your pain limit and a normal next morning.",
    "Pain above your limit, a limp, or the hip slipping or catching: stop. Repeat the last clean step next time.",
    "Worse the next morning: drop back one step for 2 to 3 days.",
    "No build-ups above 80% until the front of the hip progression below is clean through its third step.",
    "From step 5 on, finish each session with easy runs: 6 x 60 yards at 60%, walking back. Add 2 a week up to 12.",
    "Flat, even ground. Turf or a track, not a road shoulder.",
]

LEG_PROGRESS = [
    ("Box squat", "Bodyweight first, then one dumbbell at 35 to 50 lb. Add 10 lb a session while the next morning is normal, or up to 20 if your therapist agrees. Move to a barbell at about 70 lb. The box comes down 1 inch only when your therapist says so, or after two Sundays at 0 to 1 out of 10. Never below thighs level."),
    ("Trap bar deadlift", "From blocks, high handles level with the bottom of your kneecap. Week 1: 4 sets only, 135, 155, 175, 185. Stop sooner if a set leaves fewer than 4 reps or anything is felt in the hip. 185 is the ceiling that week however easy it feels. Then add 10 to 20 lb a week. The blocks come down 1 to 2 inches a week at most, in step with your box squat height."),
    ("Split squat", "Bodyweight with a tall pad stack and a medium stride. Take a pad out each week. Add dumbbells in week 2 or 3."),
    ("Step-up", "12 inch box at bodyweight, then 14 to 16 inches, then dumbbells."),
    ("Dumbbell RDL", "Start light, 25 to 35 lb each hand. Add 10 lb a week inside your pain-free depth."),
    ("Nordic", "From week 3 of Phase 2: 2 x 5 with a heavy band, then 3 x 5, then a lighter band."),
    ("Copenhagen", "From week 3 of Phase 2: short version 2 x 6 each side, then 3 x 8. Long version in Phase 3."),
    ("Front of the hip", "Only with your therapist's okay. Step 1: seated knee lift, 5 holds of 5 seconds each side. Step 2: standing knee hold just below hip height, 3 holds of 20 seconds. Step 3: banded knee drive, 3 x 8 each side. One step a week, each at 0 to 1 out of 10 with a normal next morning."),
]

# ------------------------------------------------------------------ tests
TESTS = [
    {
        "id": "pain", "name": "Pain scale", "when": "Every exercise",
        "steps": [
            "0 is nothing. 1 is barely there.",
            "2 is mild: you notice it, but it doesn't change how you move.",
            "3 or more: stop that exercise. 4 to 6 changes how you move. 7 to 10 is severe: stop the session.",
            "Sharp pain at any number: stop.",
        ],
        "pass": "Before the doctor has named the problem: 0 to 1. After that: the number your doctor or therapist gives you, or 2 if they give none.",
    },
    {
        "id": "morning", "name": "Morning check", "when": "Every morning, before you get up",
        "steps": [
            "Before you get out of bed, rate the hip from 0 to 10.",
            "Take your first 10 steps. Note any stiffness, and whether it snaps, slips or catches.",
            "Log the number.",
        ],
        "pass": "Same as or better than yesterday. Worse: drop the newest thing you added and all loaded leg work for 2 to 3 days. Worse two mornings in a row: call the doctor.",
    },
    {
        "id": "weight", "name": "Body weight", "when": "Every morning",
        "steps": [
            "After the bathroom, before eating or drinking, in shorts.",
            "Same scale, same spot on a hard floor.",
            "Go by the 7-day average, never one day.",
        ],
        "pass": "Before the doctor agrees to a cut: a steady average. After: down 0.5 to 1 lb a week.",
    },
    {
        "id": "waist", "name": "Waist", "when": "Monday morning",
        "steps": [
            "Stand relaxed. Wrap a soft tape around your waist at the level of the navel.",
            "Keep the tape level all the way around and snug, not digging in.",
            "Read it at the end of a normal breath out. Measure twice and take the average.",
        ],
        "pass": "Trending down over 2 to 3 weeks. If your waist is shrinking and your weight is flat, that is fat loss: you are still growing.",
    },
    {
        "id": "thigh", "name": "Thigh size", "when": "Sunday morning",
        "steps": [
            "Lie on your back with your leg straight and relaxed. Mark a spot 6 inches above the top of the kneecap.",
            "Wrap the tape around the thigh at that mark, level and snug.",
            "Measure both legs at the same mark. Write both numbers down.",
        ],
        "pass": "The affected thigh stops shrinking, then closes the gap to within half an inch.",
    },
    {
        "id": "sunday", "name": "Sunday hip check", "when": "Sunday morning, after the daily hip block. Only after Gate 0.",
        "steps": [
            "Walk: this week's time from the build-up under Walking on the Moves tab, up to 30 minutes, at a normal pace. Note your worst pain and any slipping or catching.",
            "Box squat: bodyweight, arms forward, feet shoulder width apart. First check: use a box about 4 inches above the top of your kneecap. Sit to this week's box and rate it 0 to 10. Don't go lower to see how far you can get.",
            "The box comes down 1 inch only when your therapist says so, or after two Sundays at 0 to 1 out of 10.",
            "Single-leg bridge: 15 reps each side.",
            "Single-leg stance: 30 seconds each side, hands on hips, in front of a mirror.",
            "Sitting: 30 minutes in your usual chair, set up with your hips higher than your knees.",
        ],
        "pass": "Bridge: 2 out of 10 or less and both sides look and feel the same. Stance: the hip of the lifted leg doesn't drop and your body doesn't lean. Sitting and walking: 2 out of 10 or less.",
    },
    {
        "id": "hipstrength", "name": "Hip strength check, with your therapist", "when": "Before Phase 3 and before games",
        "steps": [
            "Your therapist measures both hips with a hand-held meter.",
            "Six directions: out to the side, in, forward, back, and turning in and out.",
        ],
        "pass": "The affected side within 10% of the other in every direction.",
    },
    {
        "id": "symmetry", "name": "Single-leg curl and extension comparison", "when": "Week 20, week 24, and before Phase 3. An extra check, not a gate.",
        "steps": [
            "Warm up. Start with the good leg.",
            "Find the heaviest weight that leg can do for 8 clean reps with 2 left.",
            "Do the same weight on the affected leg.",
            "Repeat on the other machine.",
        ],
        "pass": "The affected leg does 8 reps at the same weight, or at a weight no more than 10% lighter.",
    },
    {
        "id": "bench5", "name": "Bench 5-rep test", "when": "Saturday of week 20 and week 24",
        "steps": [
            "Full warm-up, then sets of 5, adding 10 lb each set with 3 minutes rest.",
            "Stop at the heaviest set of 5 that still leaves 1 rep. Use a spotter.",
            "Your estimated max is that weight times 1.17.",
        ],
        "pass": "Up from the last test. Never a grinding rep.",
    },
    {
        "id": "chinmax", "name": "Chin-up max", "when": "Saturday of week 20 and week 24",
        "steps": [
            "One set at bodyweight, full range: dead hang to chin over the bar.",
            "No swinging and no knees coming forward.",
            "Stop when a rep slows down hard.",
        ],
        "pass": "Up from the last test.",
    },
    {
        "id": "hops", "name": "Single-leg hops in place", "when": "Before running step 2, and at the Phase 3 gate",
        "steps": [
            "10 small hops in place on one leg.",
            "Land softly on the ball of the foot with the knee slightly bent and in line with the second toe.",
        ],
        "pass": "0 to 1 out of 10, no wobble, both legs the same.",
    },
    {
        "id": "slsquat", "name": "Single-leg squat to a box", "when": "Phase 3 gate",
        "steps": [
            "Set a box at your box squat height. Never lower than thighs level.",
            "Stand on one leg in front of it. Sit back until you touch the box, then stand up. 8 reps.",
        ],
        "pass": "Knee in line with the second toe, hips level, no lean, 0 to 1 out of 10.",
    },
    {
        "id": "hoptests", "name": "Hop tests for distance", "when": "End of Phase 3, and before your first game",
        "steps": [
            "Single hop: hop forward off one leg and land on the same leg. Stick it for 2 seconds. Best of 3 each leg.",
            "Triple hop: three hops in a row on the same leg. Best of 3 each leg.",
            "Divide the affected leg's distance by the good leg's.",
        ],
        "pass": "90% or better on both tests.",
    },
    {
        "id": "sprint10", "name": "10 yard sprint", "when": "End of Phase 3",
        "steps": [
            "Full speed warm-up first.",
            "Standing staggered start, front foot on the line.",
            "Sprint through a second line 10 yards away. 3 reps, full rest, take the best.",
        ],
        "pass": "Compare with your fall numbers.",
    },
    {
        "id": "5105", "name": "5-10-5 shuttle", "when": "End of Phase 3",
        "steps": [
            "Three lines 5 yards apart. Start on the middle one in a 2-point stance.",
            "Sprint 5 yards to one side and touch the line, 10 yards back across, then 5 yards through the middle.",
            "3 reps, full rest, take the best. Go both directions.",
        ],
        "pass": "Compare with your fall numbers.",
    },
    {
        "id": "3cone", "name": "3-cone", "when": "End of Phase 3",
        "steps": [
            "Three cones in an L, 5 yards apart.",
            "Run the standard pattern: out and back, then around the L and home.",
            "2 reps, full rest, take the best.",
        ],
        "pass": "Compare with your fall numbers.",
    },
    {
        "id": "dxa", "name": "Body scan (DXA)", "when": "Early January and week 24",
        "steps": [
            "Book the same machine both times.",
            "Go in the morning, before eating, normally hydrated, no training beforehand.",
        ],
        "pass": "Fat down, lean mass held or up.",
    },
]
