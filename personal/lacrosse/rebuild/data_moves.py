"""Move library for the winter rebuild plan.

One entry per exercise, stretch or drill. build.py renders these into the plan
page and into WINTER-REBUILD.md. Health details stay out of this repo: the text
only says "the affected side".
"""

GROUPS = [
    ("hip", "Daily hip block"),
    ("legs1", "Hip-safe leg work"),
    ("legs2", "Leg lifts (Phase 2 and 3)"),
    ("jump", "Jumps and landings (Phase 3)"),
    ("push", "Upper body push"),
    ("pull", "Upper body pull"),
    ("arms", "Arms, shoulders, forearms, neck"),
    ("core", "Core"),
    ("power", "Power"),
    ("engine", "Conditioning"),
    ("run", "Running and footwork (Phase 2 and 3)"),
    ("stick", "Stick and film"),
    ("stretch", "Stretches and mobility"),
    ("warm", "Warm-ups"),
]

MOVES = {}


def M(mid, name, group, steps, feel="", fix="", dose="", progress="", phase=1):
    MOVES[mid] = dict(id=mid, name=name, group=group, steps=steps, feel=feel,
                      fix=fix, dose=dose, progress=progress, phase=phase)


# ---------------------------------------------------------------- daily hip block
M("bridge_hold", "Bridge hold", "hip", [
    "Lie on your back with knees bent and feet flat, hip width apart. Place your feet so your shins are vertical when your hips are up.",
    "Flatten your lower back toward the floor and pull your ribs down.",
    "Squeeze your glutes and push through your heels until shoulders, hips and knees make one straight line.",
    "Hold and breathe normally. Lower slowly.",
], feel="Glutes, with some hamstring. Not your lower back.",
    fix="Hamstrings cramp: move your feet closer to your butt. Back arches: lower an inch and pull the ribs down again.",
    dose="3 x 30 s, rest 20 to 30 s")

M("heel_dig", "Heel dig hold", "hip", [
    "Same start position as the bridge hold. Work the affected side.",
    "Keep your hips on the floor. Dig that heel straight down and pull it toward your butt without letting it move, as if you were dragging the floor.",
    "Hold at about half effort. Breathe.",
], feel="Back of the thigh.",
    fix="Back of the thigh cramps: ease off to a third of your effort, or move the heel a little farther away.",
    dose="3 x 30 s on the affected side")

M("abd_hold", "Side-lying leg lift hold", "hip", [
    "Lie on your good side. Bend the bottom knee for balance.",
    "Keep the top leg straight and slightly behind your body, toes pointing forward or a little down.",
    "Stack your hips straight up and down. Put your top hand on your hip to feel it stay still.",
    "Lift the top leg about 6 inches and hold. Breathe.",
], feel="Side and back of your butt. Not the front of your hip.",
    fix="Hip rolls backward: roll the top hip a little forward and slide your heel up a wall behind you. Snapping or a pinch at the side of the hip: lift only about 3 inches.",
    dose="3 x 30 s on the affected side")

M("abd_lift", "Side-lying leg lifts", "hip", [
    "Same position as the hold: lying on your good side, affected leg on top.",
    "Lead with your heel. Lift to about 30 to 40 degrees in 1 second, hold 1 second, lower in 2 seconds.",
    "End the set when you can no longer keep the hip still.",
    "Affected side only. Lying on the affected hip presses on it, so train the good side standing or skip it.",
], feel="Side and back of your butt.",
    fix="Snaps on the way up or down: shorten the range, or do only the holds that day.",
    dose="2 x 15 on the affected side")

M("add_squeeze", "Adductor squeeze", "hip", [
    "Lie on your back with knees bent and feet flat.",
    "Put a ball, foam roller or folded pillow between your knees.",
    "Squeeze at about half to two thirds effort for 10 seconds, then relax for 10 seconds.",
], feel="Inner thighs.",
    fix="Groin pain above your pain limit: squeeze softer.",
    dose="5 x 10 s")

M("dead_bug", "Dead bug", "hip", [
    "Level 1: lie on your back, knees bent, feet flat, arms straight up over your shoulders.",
    "Press your lower back into the floor and keep it there.",
    "Breathe out and slowly slide one heel away until that leg is straight, then slide it back. Switch sides.",
    "Level 2, with the legs in the air, waits for your therapist's okay. It is a leg raise, and leg raises are on hold.",
], feel="Deep abs.",
    fix="Lower back lifts off the floor: shorten the slide. A snap or clunk at the front of the hip: stop and tell the therapist.",
    dose="2 x 8 each side")

# ---------------------------------------------------------------- hip-safe legs
M("leg_curl", "Lying leg curl", "legs1", [
    "Lie face down with your knees just past the edge of the pad and the roller just above your heels.",
    "Hold the handles and press your hips into the pad.",
    "Curl up in 1 second, squeeze, then lower in 3 seconds until your legs are almost straight.",
], feel="Back of the thighs.",
    fix="Hips lift off the pad: the weight is too heavy. No lying machine: use a seated curl only if the seat keeps your hips above your knees.",
    dose="Stop with 2 reps left")

M("leg_curl_1", "Single-leg lying leg curl", "legs1", [
    "Same setup as the lying leg curl, one leg at a time. Start with the affected side.",
    "Use about half of your two-leg weight. 1 second up, 3 seconds down.",
    "Do the same weight and reps on the other side, even if that side could do more.",
], feel="Back of the thigh.",
    fix="One leg at a time stops the strong side from covering for the weak one, so don't rush it.",
    dose="Stop with 2 reps left")

M("leg_ext", "Leg extension", "legs1", [
    "Set the backrest so you lean back a little and your hips stay open, more than a right angle.",
    "Line your knee up with the machine's pivot point. Pad on your lower shin, just above the ankle.",
    "Hold the handles. Straighten your legs in 1 second, squeeze the thighs for 1 second at the top, lower in 3 seconds.",
], feel="Front of the thighs.",
    fix="No swinging and no bouncing out of the bottom. Felt at the front of the hip: lean back a little more or drop the weight. If that doesn't clear it, stop.",
    dose="Stop with 2 reps left")

M("leg_ext_1", "Single-leg leg extension", "legs1", [
    "Same setup as the leg extension, one leg at a time. Start with the affected side.",
    "Straighten in 1 second, pause 1 second at the top, lower in 3 seconds.",
    "Match the weight and reps on the other side.",
], feel="Front of the thigh.",
    fix="Felt at the front of the hip: lean back more or drop the weight.",
    dose="Stop with 2 reps left")

M("hip_thrust", "Hip thrust from the floor", "legs1", [
    "Phase 1: do it from the floor. Lie on your back with knees bent and a padded bar or dumbbell low across your hips. The pad sits on the soft part, not on the hip bones.",
    "Feet flat and hip width apart. Ribs down, chin tucked.",
    "Drive through your heels until your hips are just short of a straight line. Don't push past straight.",
    "Squeeze your glutes for 1 second. Lower under control.",
    "Bench version: Phase 2, with your therapist's okay. Shoulder blades on a bench, top half only: lower your hips about 6 inches, not to the floor. Have the bar handed to you or set on blocks. Don't sit on the floor and roll it over your thighs.",
], feel="Glutes.",
    fix="Back arches at the top: stop a little lower and tuck the ribs. Anything felt at the front of the hip: lighter, or stop.",
    progress="Start with a weight you could do 15 or more reps with. Add 10 lb a week only if every set was 0 to 1 out of 10, left 2 or more reps, and the next morning was normal.",
    dose="Stop with 2 to 3 reps left")

M("sl_bridge", "Single-leg bridge", "legs1", [
    "Lie on your back with one foot flat, heel 6 to 8 inches from your butt. That is the working leg.",
    "When the good leg is working, keep the other knee bent and rest that heel lightly on the floor a little farther out. Don't hold that leg out straight. Never hug a knee to your chest.",
    "When the affected leg is working, you can hold the good leg straight out in line with the working thigh.",
    "Push through the heel and lift until shoulder, hip and knee are in line. Keep your hips level.",
    "Squeeze for 1 second at the top. Take 2 to 3 seconds to come down.",
], feel="Glute of the working leg.",
    fix="Free side of the hips drops: slow down and squeeze the working glute harder. Hamstring cramps: move the heel closer.",
    dose="Stop 2 reps short")

M("calf_stand", "Standing calf raise", "legs1", [
    "Stand with the balls of your feet on the edge of a step or plate, knees straight, holding a rack for balance.",
    "Sink your heels to a full stretch and pause 1 second.",
    "Rise as high as you can in 1 second and hold the top for 1 second.",
], feel="Calves.", fix="Bouncing: slow down and pause at both ends.")

M("calf_single", "Single-leg calf raise", "legs1", [
    "Stand on one foot on the edge of a step, holding a rack for balance.",
    "Full stretch for 1 second, up in 1 second, hold the top for 1 second.",
    "Hold a dumbbell on the working side once 12 reps is easy.",
], feel="Calf.", fix="Can't reach full height: use both feet up, one foot down.")

M("calf_bent", "Bent-knee calf raise", "legs1", [
    "Standing version: hold a rack, bend both knees about 20 to 30 degrees and keep that bend while you rise onto your toes and lower.",
    "Seated machine: only if the seat keeps your hips above your knees. Pad on your lower thighs, full range, slowly.",
], feel="The lower, deeper part of the calf.", fix="Knees straighten as you rise: reset the bend each rep.")

M("tib_raise", "Tibialis raise", "legs1", [
    "Lean your back and hips against a wall with your heels about a foot out from it, legs straight.",
    "Lift your toes and the front of your feet as high as you can. Pause 1 second.",
    "Lower slowly.",
], feel="Front of the shins.", fix="Too easy: move your heels farther from the wall.")

M("suitcase_hold", "Suitcase hold", "legs1", [
    "Take one heavy dumbbell or kettlebell from a rack or bench at knee height. Don't lift it from the floor.",
    "Stand tall with it at your side, feet hip width apart. Brace your stomach. Keep your shoulders level and don't lean either way.",
    "Hold for the time given, put it back on the rack, then switch hands.",
], feel="The side of your trunk opposite the weight, and your grip.",
    fix="Skip it if standing with the weight brings on hip pain.")

# ---------------------------------------------------------------- leg lifts, phase 2+
M("box_squat", "Box squat", "legs2", [
    "Set the box 2 inches higher than your Sunday check height. Never lower than thighs level with the floor.",
    "Stand with feet shoulder width apart or a little wider, toes turned out 15 to 30 degrees. That stance gives the hip more room.",
    "Sit down and slightly back for 2 to 3 seconds until you lightly touch the box. Stay tall. Let the knees travel forward over the toes so the hips don't have to fold as far.",
    "Knees in line with your second and third toes. Whole foot on the floor.",
    "Pause 1 second on the box without relaxing. Drive up through the whole foot.",
    "Loading order: bodyweight with arms forward, then one dumbbell held upright against your chest, then a barbell on your upper back.",
], feel="Thighs and glutes.",
    fix="A pinch at the front of the hip means the box is too low. Raise it. Never bounce off the box and never force depth.",
    progress="Add 10 lb a session while the next morning is normal, or up to 20 if your therapist agrees. In a week when the box comes down, the weight stays the same. The box comes down 1 inch only when your therapist says so, or after two Sundays at 0 to 1 out of 10.",
    phase=2)

M("trap_dl", "Trap bar deadlift from blocks", "legs2", [
    "Set the trap bar on blocks or plates so the high handles are level with the bottom of your kneecap. Stand in the middle with feet hip width apart.",
    "Push your hips back, bend your knees and grip the handles. Flat back, chest proud, arms straight.",
    "Take a breath and brace. Push the floor away so hips and shoulders rise together.",
    "Stand tall and squeeze your glutes. Don't lean back. Lower the same way, under control.",
], feel="Glutes and thighs, with your back working to hold position.",
    fix="Pinch at the front of the hip at the bottom: raise the blocks 2 inches. No trap bar: pull a barbell from rack pins or blocks set just below the knee, same cues.",
    progress="Week one: 4 sets only. 135, 155, 175, 185. Stop sooner if a set leaves fewer than 4 reps or anything is felt in the hip. 185 is the ceiling that week however easy it feels. After that, add 10 to 20 lb a week. The blocks come down 1 to 2 inches a week at most, in step with your box squat height.",
    phase=2)

M("db_rdl", "Dumbbell RDL", "legs2", [
    "Stand tall holding two dumbbells in front of your thighs. Knees soft and fixed at that bend.",
    "Push your hips straight back, like shutting a car door with your butt. Back flat. The dumbbells slide down your legs.",
    "Go only as low as you can with a flat back and no pinch at the hip, usually just below the knee to mid shin.",
    "Stand up by driving your hips forward. Squeeze the glutes at the top.",
], feel="Hamstrings and glutes.",
    fix="Lower back rounds: you went too low. Knees bend more as you go down: keep them fixed.",
    phase=2)

M("split_squat", "Split squat", "legs2", [
    "Take a medium stride, not a long one, and stay in that split stance. Back heel up. Most of your weight on the front leg.",
    "Put a stack of pads under the back knee. Start with a tall stack so the front hip never bends past a right angle.",
    "Lower straight down for 2 to 3 seconds until the back knee touches the pad.",
    "Push through the front heel and midfoot to stand. Front knee in line with the toes.",
], feel="Thigh and glute of the front leg.",
    fix="Pinch at the front of the front hip: raise the pad stack or shorten the stride. Affected leg behind: lean your chest forward a little and keep your belt buckle tucked up. A pull or pinch at the front of the back hip: stop, and train that side with step-ups instead.",
    progress="Bodyweight first. Take one pad out each week if it stays pain free. Then add dumbbells.",
    phase=2)

M("step_up", "Step-up", "legs2", [
    "Put your whole foot on a 12 to 14 inch box. Lean your chest slightly forward.",
    "Push through that heel to stand up on the box. The back foot only balances. Don't jump off it.",
    "Stand tall at the top. Step down slowly, taking 3 seconds, with the same leg doing the work.",
], feel="Glute and thigh of the top leg.",
    fix="Knee caves in or the hip pinches: use a lower box and watch it in a mirror.",
    phase=2)

M("lat_step_down", "Lateral step-down", "legs2", [
    "Stand sideways on a 6 to 8 inch step on the working leg, the other foot hanging off the side.",
    "Slowly bend the working knee and lower the other heel to tap the floor. Put no weight on it.",
    "Keep the knee over the second toe and your hips level. Stand back up.",
], feel="Glute and thigh of the standing leg.",
    fix="Hip drops or knee caves: use a lower step and go slower.",
    phase=2)

M("rev_lunge", "Reverse lunge", "legs2", [
    "Stand tall. Take a short step back and lower the back knee toward the floor.",
    "Keep the front shin close to vertical and your chest leaning slightly forward.",
    "Go only as deep as stays pain free. Push through the front foot to return.",
], feel="Thigh and glute of the front leg.",
    fix="Hip pinch on the front leg: don't go as deep. A pull at the front of the back hip: stop.", phase=3)

M("band_walk", "Banded side walks", "legs2", [
    "Put a mini band just above your knees. Sink into a quarter squat with your chest up.",
    "Step sideways 6 to 12 inches, then bring the trailing foot in without letting the feet touch.",
    "Keep your knees pushed out against the band and your toes forward the whole time.",
], feel="Sides of your butt.", fix="Rocking side to side: take smaller steps.", phase=2)

M("hip_hike", "Hip hike", "legs2", [
    "Stand on the working leg on a step, the other foot hanging off the side. Both knees straight. Hold something for balance.",
    "Start with your hips level. Hike the free hip up using the hip of the standing leg.",
    "Return to level. Don't drop below level. No leaning.",
], feel="Side of the hip on the standing leg.", fix="Leaning: hold on with both hands and slow down.", phase=2)

M("nordic", "Band-assisted Nordic", "legs2", [
    "Kneel on a pad. A partner holds your ankles down, or hook them under something solid.",
    "Loop a heavy band from a high anchor in front of you under your arms to take some of your weight.",
    "Keep a straight line from knees to head. Lower your body forward as slowly as you can, 3 to 5 seconds.",
    "Catch yourself in a push-up position, push back up and pull with your hamstrings to return.",
], feel="Hamstrings, hard.",
    fix="Never bend at the hips to make it easier. Use more band help instead.", phase=2)

M("copenhagen", "Copenhagen plank", "legs2", [
    "Short version: lie on your side on your forearm, top knee bent and resting on a bench, bottom leg under the bench.",
    "Lift your hips until your body is straight from shoulders to knees. Hold 2 seconds, then lower.",
    "Long version, Phase 3: the same thing with the top leg straight and the ankle on the bench.",
], feel="Inner thigh of the top leg.",
    fix="Groin pain above your pain limit: stay with the short version, or just hold the top position.", phase=2)


M("knee_lift_seated", "Seated knee lift", "legs2", [
    "Only with your therapist's okay. This is step 1 of the front of the hip progression.",
    "Sit tall on the front of a chair that keeps your hips above your knees.",
    "Lift one knee 2 to 3 inches off the seat without leaning back. Hold 5 seconds. Lower.",
], feel="Front of the hip, working gently.", fix="Leaning back or a pinch: lift lower.", dose="5 holds of 5 s each side", phase=2)

M("knee_hold_stand", "Standing knee hold", "legs2", [
    "Only with your therapist's okay. Step 2 of the front of the hip progression.",
    "Stand tall on one leg with a hand on a wall.",
    "Lift the other knee to just below hip height, toes pulled up. Hold. No leaning back.",
], feel="Front of the lifted hip and the side of the standing hip.", fix="Pinch at the top: hold lower.", dose="3 holds of 20 s each side", phase=2)

M("knee_drive_band", "Banded knee drive", "legs2", [
    "Only with your therapist's okay. Step 3 of the front of the hip progression.",
    "Put a mini band around both feet. Stand tall with a hand on a wall.",
    "Drive one knee up to just below hip height fast, then lower slowly. No leaning back.",
], feel="Front of the hip.", fix="Snap or pinch: go back to the standing hold.", dose="3 x 8 each side", phase=2)
M("sled_back", "Backward sled drag", "legs2", [
    "Face the sled holding the straps or handles with straight arms. Lean back slightly.",
    "Walk backward with short, quick steps, pushing through the front of your feet. Knees travel over the toes.",
    "Start light and stay smooth. Your thighs should burn. Your hip should not hurt.",
], feel="Front of the thighs.", fix="Hip hurts: lighter sled, shorter steps.", phase=2)

M("sled_march", "Sled march", "legs2", [
    "Hands on the sled poles, body leaning forward in a straight line from head to heel.",
    "March it forward with strong steps. Each foot pushes straight back.",
    "Stand taller and take short steps for the first two weeks.",
    "Lift the knees only as high as stays pain free. Light load first.",
], feel="Glutes, thighs and calves.", fix="Hip pinches as the knee comes up: shorter steps, more upright.", phase=2)

# ---------------------------------------------------------------- jumps
M("pogo", "Pogo hops", "jump", [
    "Quick small bounces on the balls of your feet.",
    "Knees nearly straight, ankles stiff, as little time on the ground as you can.",
], feel="Calves and ankles.", fix="Heels hitting the ground: smaller, quicker bounces.", phase=3)

M("snap_down", "Snap-down", "jump", [
    "Stand tall on your toes with arms overhead.",
    "Drop fast into an athletic stance: hips back, knees over toes, chest over knees, feet flat. Freeze for 2 seconds.",
    "Quarter squat depth only until deep bending is pain free.",
], feel="Thighs and glutes catching you.", fix="Knees cave in: push them out over the toes.", phase=3)

M("broad_jump", "Broad jump", "jump", [
    "Feet hip width apart, toes behind a line. Swing your arms back as you sit your hips back.",
    "Jump out as far as you can. Land softly on both feet and stick it for 2 seconds.",
    "Measure from the line to your back heel.",
], feel="Whole lower body.", fix="Falling forward on landing: jump a little shorter and stick it.", phase=3)

M("skater", "Skater bound", "jump", [
    "Stand on one leg. Jump sideways and land on the other leg.",
    "Stick the landing for 1 to 2 seconds: knee over toes, hips level, chest up.",
    "Bound back the other way.",
], feel="Outside of the hip and thigh.", fix="Wobbling: shorter bounds until you can stick every one.", phase=3)

M("cmj", "Countermovement jump", "jump", [
    "Stand tall, hands on hips. Dip quickly to about a quarter squat and jump as high as you can.",
    "Land softly. Rest 30 to 45 seconds between jumps.",
    "Measure with a jump mat, a phone app that times your air time, or chalk on a wall.",
], feel="Whole lower body.", fix="Slow dip: think fast down, fast up.", phase=3)

# ---------------------------------------------------------------- push
M("bench", "Bench press", "push", [
    "Lie with your eyes under the bar. Squeeze your shoulder blades together and down, and keep them there for the whole set. Chest up.",
    "Grip wide enough that your forearms are vertical at the bottom when seen from the front.",
    "Feet flat. If pushing with your legs bothers the hip, keep the feet planted and don't drive with them.",
    "Lower for 2 to 3 seconds to your lower chest, just below the nipple line. Elbows 45 to 60 degrees from your ribs. No bounce.",
    "Press up and slightly back toward the rack. Use a spotter on heavy sets.",
], feel="Chest and triceps, not the front of your shoulders.",
    fix="Felt in the shoulders: reset the shoulder blades and tuck the elbows a little more.",
    progress="Ladder: add 5 lb next week if the last set left 1 to 3 reps and moved fast. Slow: same weight. Grind or miss: drop 10%.")

M("paused_bench", "Paused bench press", "push", [
    "Same setup as the bench press.",
    "Lower for 2 to 3 seconds and stop dead on your chest for 1 full second. Stay tight, don't relax into it.",
    "Press up and slightly back.",
], feel="Chest and triceps.",
    fix="Bar sinks into the chest during the pause: keep the shoulder blades pinched and the chest high.",
    progress="Start at Monday's bench weight. Add 5 lb when all four sets leave 2 or more reps.")

M("incline", "Incline bench press", "push", [
    "Set the bench to about 30 degrees. Same shoulder blade setup as the bench press.",
    "Lower for 2 to 3 seconds to your upper chest, just below the collarbones. Elbows 45 to 60 degrees.",
    "Press straight up.",
], feel="Upper chest and shoulders.",
    fix="Butt lifts off the seat: lower the weight.",
    progress="Ladder: add 5 lb next week if the last set left 1 to 3 reps and moved fast.")

M("db_bench", "Dumbbell bench press", "push", [
    "Have a spotter hand you the dumbbells, or sit with them on your thighs and lie back keeping your knees low. Don't kick them up hard with your knees: that bends the hip sharply.",
    "Shoulder blades back and down. Start with the dumbbells over your chest.",
    "Lower for 2 to 3 seconds until your hands are level with your chest and you feel a stretch.",
    "Press up and slightly together.",
    "At the end, lower them to the floor beside you or have the spotter take them. Don't rock up with them.",
], feel="Chest.", fix="Shoulders ache at the bottom: turn your palms in a little and tuck the elbows.")

M("db_shoulder_press", "Seated dumbbell shoulder press", "push", [
    "Sit on a pad or a high seat so your hips are above your knees, back flat against an upright bench, feet flat.",
    "Have the dumbbells handed to you. Don't kick them up with your knees.",
    "Start with the dumbbells at shoulder height, elbows slightly in front of your body.",
    "Press up and slightly in. Lower to chin level. Don't arch your lower back.",
], feel="Shoulders and triceps.", fix="Lower back arches: squeeze your stomach and lower the weight.")

M("landmine", "Landmine press", "push", [
    "Stand tall with feet hip width apart and slightly staggered, holding the end of the bar at your shoulder.",
    "Press up and forward until your arm is straight, reaching a little at the top.",
    "Lower in 2 seconds. Brace so your body doesn't twist.",
], feel="Shoulder and upper chest.", fix="Body twists: lighter weight, squeeze the glutes.")

M("pushup", "Push-up", "push", [
    "Hands just outside shoulder width, body in one straight line.",
    "Lower your chest to the floor with elbows about 45 degrees from your ribs. Press up.",
    "Warm-up reps only: easy and smooth.",
], feel="Chest, shoulders and triceps.", fix="Hips sag: squeeze glutes and stomach.")

# ---------------------------------------------------------------- pull
M("chinup", "Chin-up", "pull", [
    "Use a step to get on and off the bar. Don't jump up or drop down.",
    "Underhand grip, shoulder width. Start from a dead hang with your shoulders pulled slightly down.",
    "Pull until your chin clears the bar. Chest up, elbows driving down to your ribs.",
    "Lower in 2 to 3 seconds to straight arms.",
    "Bar too low to hang with straight legs: bend your knees and keep your feet behind you. Thighs stay in line with your body. Never bring your knees forward. No swinging.",
], feel="Lats and biceps.",
    fix="Can't get 6 reps: do sets that each stop 1 rep short until you reach 20 total reps.",
    progress="When 4 x 8 is easy, add weight with a dip belt.")

M("weighted_chin", "Weighted chin-up", "pull", [
    "Same as the chin-up, with weight hanging from a dip belt.",
    "A dumbbell held between your feet works the hip flexors, so don't use one.",
    "Full range on every rep. If your chin doesn't clear the bar, the weight is too heavy.",
], feel="Lats and biceps.",
    fix="No dip belt: wear a loaded backpack, or do slower bodyweight reps with a 3 second lowering.",
    progress="Add 5 lb when all four sets reach 6 reps.")

M("cs_db_row", "Chest-supported dumbbell row", "pull", [
    "Set an incline bench to 30 to 45 degrees and lie chest down with your feet on the floor.",
    "Let the dumbbells hang. Pull your elbows back toward your hips.",
    "Squeeze your shoulder blades for 1 second. Lower in 2 seconds.",
], feel="Middle of the back and lats.", fix="Chest lifts off the bench: lighter weight.")

M("cs_bar_row", "Chest-supported barbell or T-bar row", "pull", [
    "Use a chest-supported T-bar machine, or lie chest down on a high flat bench with a barbell underneath.",
    "Pull the bar to the lower chest or upper stomach. Elbows about 45 degrees from your body.",
    "Pause 1 second at the top. Lower in 2 seconds.",
], feel="Whole upper back.", fix="No setup for it: use the dumbbell version with heavier dumbbells.")

M("one_arm_row", "One-arm dumbbell row, standing", "pull", [
    "Stand with one hand on a rack or bench, feet staggered, back flat.",
    "Pull the dumbbell to your hip with the elbow close to your side. Pause, then lower slowly.",
    "Don't put a knee up on the bench: that bends the hip sharply.",
], feel="Lat and middle of the back.", fix="Body twists: lighter weight.", phase=2)

M("sa_pulldown", "Straight-arm cable pulldown", "pull", [
    "Stand facing a high cable with a rope or straight bar. Step back and stand tall with soft knees.",
    "Arms straight with a small bend at the elbow. Pull the bar down in an arc to your thighs.",
    "Pause 1 second, then let it rise slowly to eye level.",
], feel="Lats, down the sides of your back. Not the triceps.", fix="Elbows bending: the weight is too heavy.")

M("face_pull", "Face pull", "pull", [
    "Set a rope at upper chest height.",
    "Pull it toward your eyes with elbows high and thumbs pointing back.",
    "Squeeze the backs of your shoulders for 1 second. Return slowly.",
], feel="Backs of the shoulders and upper back.", fix="Leaning back: lighter weight, stagger your feet.")

M("rear_delt_fly", "Rear delt fly", "pull", [
    "Lie chest down on an incline bench with light dumbbells.",
    "Raise your arms out to the sides with a slight bend in the elbows.",
    "Squeeze for 1 second at the top. Lower slowly.",
], feel="Backs of the shoulders.", fix="Shrugging: lighter dumbbells.")

M("dead_hang", "Dead hang", "pull", [
    "Hang from a bar with a shoulder width grip.",
    "Keep your shoulders slightly pulled down, not jammed up by your ears.",
    "Breathe and hold for the time given.",
], feel="Grip, lats and a stretch through the shoulders.", fix="Grip fails early: chalk, and build the time up.")

M("pull_apart", "Band pull-apart", "pull", [
    "Hold a light band at chest height with straight arms, hands shoulder width apart.",
    "Pull it apart until it touches your chest, squeezing the shoulder blades together.",
    "Return slowly.",
], feel="Upper back and backs of the shoulders.", fix="Shrugging: keep the shoulders down.")

M("scap_pullup", "Scap pull-up", "pull", [
    "Hang from a bar with straight arms.",
    "Without bending your elbows, pull your shoulder blades down and together so your body rises an inch or two.",
    "Lower slowly.",
], feel="Lower shoulder blade muscles.", fix="Elbows bending: smaller movement.")

# ---------------------------------------------------------------- arms, shoulders, forearms, neck
M("db_curl", "Dumbbell curl", "arms", [
    "Stand tall with elbows at your sides and palms forward.",
    "Curl without swinging. Squeeze at the top.",
    "Lower in 2 to 3 seconds to straight arms.",
], feel="Biceps.", fix="Swinging: stand with your back against a wall.")

M("hammer_curl", "Hammer curl", "arms", [
    "Same as the dumbbell curl with palms facing each other the whole time.",
    "Lower in 2 to 3 seconds.",
], feel="Outer biceps and forearms.", fix="Swinging: lighter weight.")

M("pushdown", "Rope triceps pushdown", "arms", [
    "Set a rope on a high cable. Stand tall with elbows pinned to your sides.",
    "Push down and spread the rope apart at the bottom. Squeeze for 1 second.",
    "Let it rise until your forearms are just above level.",
], feel="Back of the upper arms.", fix="Elbows drifting forward: step closer and lighten it.")

M("oh_tri", "Overhead triceps extension", "arms", [
    "Stand tall with ribs down. Hold a rope from a low cable, or one dumbbell in both hands, overhead.",
    "Keep your elbows pointing forward and up. Lower behind your head until you feel a stretch.",
    "Straighten your arms without flaring the elbows.",
], feel="Back of the upper arms, with a stretch at the bottom.", fix="Lower back arches: squeeze your stomach, stagger your feet.")

M("lat_raise", "Lateral raise", "arms", [
    "Stand with a slight lean forward, dumbbells at your sides.",
    "Raise them out to shoulder height, leading with your elbows.",
    "Take 2 seconds to lower.",
], feel="Sides of the shoulders.", fix="Shrugging or swinging: lighter dumbbells.")

M("wrist_curl", "Wrist curl and reverse wrist curl", "arms", [
    "Wrist curl: stand holding a barbell behind your thighs, palms facing back. Let it roll toward your fingertips, then curl your wrists up.",
    "Reverse wrist curl: stand holding a light bar in front, palms down, elbows bent to 90 degrees at your sides. Lower your knuckles, then raise them.",
    "Slow reps. These build the grip and wrist strength your checks and stick control run on.",
], feel="Forearms.", fix="Elbows moving: pin them to your sides.")

M("plate_pinch", "Plate pinch hold", "arms", [
    "Pinch two 10 lb plates together, smooth sides out, between your thumb and fingers.",
    "Hold them at your side for the time given. Switch hands.",
], feel="Thumb and fingers.", fix="Too easy: two 25s, or three 10s.")

M("neck", "Neck holds", "arms", [
    "Sit or stand tall. Put your hand on your forehead and push your head into it at half effort for 10 seconds without moving.",
    "Repeat with your hand on the back of your head, then on each side.",
], feel="Neck muscles, all the way around.", fix="Pain or tingling: stop.")

# ---------------------------------------------------------------- core
M("pallof", "Pallof press", "core", [
    "Stand sideways to a cable or band set at chest height, feet hip width apart, hands at your chest.",
    "Press straight out. Hold 2 seconds without letting it twist you.",
    "Bring it back to your chest.",
], feel="Deep abs and the sides of your trunk.", fix="Twisting toward the cable: step in, or use less weight.")

M("side_plank", "Side plank", "core", [
    "Lie on your side with your forearm under your shoulder. Knees bent is easier, feet stacked is harder.",
    "Lift your hips until your body is one straight line. Hold.",
    "Phase 2 progression: lift the top leg 6 to 8 inches for 2 seconds, then lower.",
], feel="The side of your trunk and hip nearest the floor.", fix="Hips sag or it hurts the hip on the floor: use the knees-bent version.")

M("front_plank", "Front plank", "core", [
    "Forearms under your shoulders, legs straight, feet hip width apart.",
    "Squeeze your glutes and thighs, pull your ribs down and hold one straight line.",
], feel="Abs.", fix="Hips sag or pike up: reset, shorter holds.")

M("farmer_carry", "Farmer carry", "core", [
    "Pick up two heavy dumbbells or a trap bar. Stand tall with shoulders back.",
    "Walk 30 yards with short, quick steps.",
], feel="Grip, upper back and trunk.", fix="Walking with the weight brings on hip pain: do the suitcase hold instead.", phase=2)

# ---------------------------------------------------------------- power
M("mb_chest_tk", "Tall-kneeling med ball chest pass", "power", [
    "Only after Gate 0. Kneel on a pad on both knees with your hips straight, holding an 8 to 12 lb ball at your chest.",
    "Explode a pass into a wall 6 to 8 feet away.",
    "Catch it and reset. Every rep at full effort.",
], feel="Chest, shoulders and triceps firing fast.", fix="Hips fold back as you throw: squeeze your glutes first.")

M("mb_chest_stand", "Standing med ball chest pass", "power", [
    "Stand in an athletic stance 8 to 10 feet from a wall, ball at your chest.",
    "Step into the pass and throw it as hard as you can.",
    "Reset fully between reps.",
], feel="Whole body pushing through the ball.", fix="Throw is slow: use a lighter ball.", phase=2)

# ---------------------------------------------------------------- conditioning
M("ube_steady", "Arm bike, steady", "engine", [
    "Set the seat so your hips sit higher than your knees and the pedal axle is at shoulder height. Sit tall.",
    "Ride at 6 out of 10 effort, a pace where you can talk in short sentences.",
    "Switch direction every 5 minutes.",
    "Start at 10 to 12 minutes and add 2 to 3 minutes a week. It is a new load for your shoulders and elbows.",
], feel="Shoulders, arms and breathing.", fix="No arm bike: battle ropes, seated before Gate 0. After Gate 0 the swim is the other choice.")

M("ube_intervals", "Arm bike intervals", "engine", [
    "5 minutes easy.",
    "Rounds of 30 seconds hard at 8 out of 10, then 60 seconds easy. Start with 6 rounds and add 1 a week up to 10.",
    "5 minutes easy.",
], feel="Hard breathing, burning shoulders.", fix="Hard rounds fading badly, or a shoulder or elbow ache the next day: fewer rounds this week.")

M("ropes", "Battle ropes", "engine", [
    "Before Gate 0: sit on a bench or box with your hips higher than your knees, one rope end in each hand. After Gate 0 you can kneel on a pad on both knees or stand tall.",
    "Make fast alternating waves for 20 seconds, then rest 40 seconds.",
    "10 rounds.",
], feel="Shoulders, arms and breathing.", fix="Waves die halfway down the rope: step closer to the anchor.")

M("swim_pull", "Swim with a pull buoy", "engine", [
    "Only after Gate 0. Put a pull buoy between your thighs so your legs float and stay still.",
    "Swim freestyle with your arms only. No kicking and no breaststroke.",
    "No flip turns and no tuck at the wall. Push off gently with the good leg. Use the ladder to get out.",
    "8 to 12 repeats of 50 yards (two lengths) at steady effort, 20 to 30 seconds rest between.",
], feel="Lats, shoulders and breathing.", fix="Hip aches afterward: skip the pool and tell the therapist.")

M("walk", "Walking", "engine", [
    "Only after Gate 0. Before that, walk only what the day needs.",
    "Flat ground, normal stride. Start with 10 minutes.",
    "Add 5 minutes every 2 days if the walk stays inside your pain limit with no slipping or catching, and the next morning is normal.",
    "Build to 30 minutes. Don't add time on icy ground.",
], feel="Easy.", fix="Limping or pain climbing as you go: stop, and get seen that day.")

# ---------------------------------------------------------------- running and footwork
M("speed_warmup", "Speed warm-up", "run", [
    "Jog 3 minutes.",
    "Two-leg bridges 2 x 10, then side-lying leg lifts 10 on the affected side.",
    "A march 2 x 15 yards, pogo hops 2 x 10.",
    "Build-ups 3 x 40 yards at 60, 70 and 80%. On running step 5, hold them to 70%.",
    "No hamstring stretches.",
], feel="Warm and loose, not tired.", fix="Anything above your pain limit in the warm-up: stop the session.", phase=2)

M("walk_jog", "Walk and jog intervals", "run", [
    "Flat, even ground. Jog at a pace where you could hold a conversation.",
    "Alternate jogging and walking for the times given.",
    "Short, quick steps. Land under your hips.",
], feel="Easy breathing.", fix="Pain above your limit or a limp: stop there. Repeat the last clean step next time.", phase=2)

M("buildups", "Build-ups", "run", [
    "Jog into a smooth speed-up over 40 yards.",
    "Reach your target speed in the last 10 to 15 yards, then slow down gradually.",
    "60% is easy. 80% is fast and relaxed. 90% is fast but not all out.",
], feel="Smooth and tall.", fix="Never stop short: take 10 to 15 yards to slow down.", phase=2)

M("a_skip", "A march and A skip", "run", [
    "A march: walk forward lifting one knee to just below hip height with toes up. The opposite arm drives. Stay tall.",
    "A skip: the same shape with a small skip. Push the other foot down under your hips.",
    "Keep the knee just below hip height until your therapist clears higher.",
], feel="Springy and rhythmic.", fix="Knee lift pinches the hip: lift lower. Still pinches: stop the skips for the day.", phase=2)

M("sprint20", "20 yard sprints", "run", [
    "Standing staggered start.",
    "Run hard for 20 yards.",
    "Slow down over 10 to 15 yards. Never stop short.",
], feel="Powerful, with no pain.", fix="Any pain: end the session and go back one step.", phase=2)

M("falling_start", "Falling start", "run", [
    "Stand tall with feet together.",
    "Lean forward from the ankles until you have to step.",
    "Sprint 10 yards.",
], feel="A hard push on the first three steps.", fix="Standing up too early: keep the lean for the first 5 yards.", phase=3)

M("breakdown_start", "Break-down start", "run", [
    "Set up in a defensive breakdown: knees bent, weight on the balls of your feet, stick out, feet chopping.",
    "Sprint on a partner's signal or a dropped ball.",
], feel="Explosive first step.", fix="Rocking back before you go: stay on the balls of your feet.", phase=3)

M("shuffle", "Lateral shuffle", "run", [
    "Athletic stance, hips low, chest up.",
    "Shuffle sideways without crossing your feet or letting them touch.",
    "Push off the trailing foot. Stay at the same height.",
], feel="Outer hips and thighs.", fix="Bobbing up and down: lower and slower.", phase=2)


M("backpedal", "Backpedal, turn and run", "run", [
    "Backpedal 10 yards with short quick steps, hips low, chest over your toes.",
    "Turn and run: open your hips to one side with a drop step and sprint 10 yards. Do both sides.",
    "Speed climbs over three sessions: 60%, then 80%, then full speed.",
], feel="A smooth turn with no pinch or slip at the hip.", fix="Anything felt in the hip on the turn: drop back to the speed that was clean.", phase=2)

M("easy_runs", "Easy runs", "run", [
    "Run 60 yards at about 60%, tall and relaxed.",
    "Walk back to the start. That is your rest.",
    "Start with 6. Add 2 a week up to 12.",
], feel="Easy. This rebuilds running volume before team conditioning.", fix="Form falling apart: stop there for the day.", phase=2)
M("shuffle_drop", "Shuffle into drop step", "run", [
    "From your stance, shuffle 3 steps without crossing.",
    "Swing the trail foot back so your hips turn 45 degrees.",
    "Run 5 yards.",
], feel="A quick hip turn with no pinch.", fix="Hip pinches or slips on the turn: stop for the day. Next time, 70% and a smaller drop step.", phase=2)

M("drop_recover", "Drop step and recover", "run", [
    "Sprint 10 yards.",
    "Drop step and open your hip.",
    "Sprint 10 yards to recover.",
], feel="Fast hips.", fix="Wide, slow turn: shorter drop step.", phase=3)

M("approach", "Approach and breakdown", "run", [
    "Sprint at a cone from 10 to 15 yards.",
    "Chop your feet over the last 3 to 5 yards and sink into your stance, stick out, a stick's length away.",
    "Hold 2 seconds. Do half from each side.",
], feel="Under control on arrival.", fix="Overrunning the cone: start chopping earlier.", phase=2)

M("decel", "Deceleration ladder", "run", [
    "Sprint 20 yards.",
    "Stop in 3 steps and hold the stance for 2 seconds.",
], feel="Thighs braking hard.", fix="Taking more than 3 steps: run the approach a little slower.", phase=3)

M("shuffle_sprint", "Lateral shuffle to sprint", "run", [
    "Shuffle 5 yards.",
    "Open your hip and sprint 10 yards.",
], feel="A clean switch from sideways to forward.", fix="False step backward: push off the inside edge of the back foot.", phase=3)

M("mirror", "Mirror drill", "run", [
    "Face a partner 3 yards away between two cones 5 yards apart.",
    "The partner moves side to side for 6 seconds. Stay square in front of them. Feet never cross.",
], feel="Reactive feet.", fix="Reaching with the stick instead of moving your feet: hands behind your back.", phase=3)

M("fly10", "Fly 10", "run", [
    "Build up over 20 yards.",
    "Run the next 10 yards at 90 to 95%.",
    "Ease off over 20 yards.",
], feel="Fast and relaxed.", fix="Straining: you are above 95%. Back off.", phase=3)

# ---------------------------------------------------------------- stick and film
M("wall_ball", "Stationary wall ball", "stick", [
    "Stand 7 to 10 yards from a wall with your feet set. No shuffling until Phase 2. Before Gate 0, skip the hard passes.",
    "Right hand, 50 throws and catches. Left hand, 50.",
    "Quick stick: catch and release in one motion, 25 each hand.",
    "Catch right, switch hands, throw left: 30. Then the other way: 30.",
    "Top hand only, 20 each side.",
    "Finish with 20 hard, accurate passes each hand at a taped square at head height.",
], feel="About 300 touches in 15 minutes.", fix="Dropping it on the off hand: give that hand the extra reps.")

M("poke_check", "Poke check on a target", "stick", [
    "Hang a ball on a string, or tape a target on a post, at stick height.",
    "Stand in a staggered stance with your feet under you. No lunging.",
    "Snap the bottom hand through to poke the target, then recover to your stance.",
], feel="Quick hands, quiet feet.", fix="Leaning in: step closer instead.")

M("film", "Film study", "stick", [
    "20 minutes, twice a week.",
    "Watch one of your own games and one college close defender.",
    "For each clip write one line on: approach, feet, stick position, off-ball position, talk.",
    "Pick one habit to fix and write it at the top of the page.",
], feel="One clear thing to work on.", fix="Just watching: pause every clip and write the line.")

# ---------------------------------------------------------------- stretches and mobility
M("doorway_pec", "Doorway chest stretch", "stretch", [
    "Put your forearm on a door frame with the elbow at shoulder height.",
    "Step through gently until you feel a stretch across the chest.",
    "Hold 30 seconds, twice each side.",
], feel="Chest and front of the shoulder.", fix="Pinch at the front of the shoulder: lower the elbow.")

M("lat_stretch", "Seated lat stretch", "stretch", [
    "Sit tall on a bench with your feet flat and your hips higher than your knees.",
    "Reach one arm straight overhead and hold that wrist with the other hand.",
    "Lean away from the raised arm until you feel the stretch down your side. Keep both sides of your butt on the bench.",
    "Hold 30 seconds, twice each side.",
], feel="Side of the back, under the arm.", fix="Felt in the hip or lower back: lean less. Don't do this one standing with your hips pushed out to the side. That is an outer thigh stretch, and those are on hold.")

M("tspine_roller", "Upper back on a foam roller", "stretch", [
    "Lie with the roller under your upper back, hands behind your head, hips on the floor.",
    "Arch back gently over the roller. 5 slow reps.",
    "Move the roller up an inch and repeat at 3 or 4 spots.",
], feel="Upper back opening up.", fix="Lower back arching: keep your ribs down and hips on the floor.")

M("calf_wall", "Wall calf stretch", "stretch", [
    "Hands on a wall, one foot back with the heel down and knee straight. Lean in. Hold 30 seconds.",
    "Repeat with the back knee slightly bent to reach the lower calf.",
    "Twice each side.",
], feel="Calf.", fix="Felt in the hip of the back leg: shorten the stance.")

M("forearm_stretch", "Forearm stretches", "stretch", [
    "Arm straight out, palm up. Pull the fingers back with the other hand. Hold 30 seconds.",
    "Then palm down, pull the hand toward you. Hold 30 seconds.",
], feel="Both sides of the forearm.", fix="Tingling: ease off.")

M("neck_stretch", "Neck side stretch", "stretch", [
    "Sit tall. Tilt your ear toward your shoulder.",
    "Let the opposite arm hang heavy. Hold 30 seconds, each side.",
], feel="Side of the neck and top of the shoulder.", fix="Pain or tingling: stop.")

M("cross_body", "Cross-body shoulder stretch", "stretch", [
    "Bring one arm across your chest.",
    "Pull it in with the other arm above the elbow. Hold 30 seconds, each side.",
], feel="Back of the shoulder.", fix="Pinch at the front: lower the arm a little.")

M("prone_lie", "Lying on your stomach", "stretch", [
    "Lie face down with your head turned to one side for 3 to 5 minutes.",
    "This is a resting position, not a stretch. It lets the front of the hips settle.",
], feel="Relaxed.", fix="Pinches: put a pillow under your hips.")

M("foam_roll", "Foam rolling, allowed areas", "stretch", [
    "Before Gate 0: upper back and lats only, 60 seconds each, slow.",
    "After Gate 0, add hamstrings and calves, 60 seconds each.",
    "Quads, after Gate 0: only the middle of the thigh. Stay out of the hip crease.",
    "Never the side or front of the affected hip.",
    "Lats: lie on your side with the roller under your armpit and the bottom arm reaching overhead. Roll a few inches toward your ribs and back. Good side down only before Gate 0.",
], feel="Pressure, not pain.", fix="Sharp or bruised feeling: lighter pressure.")

# ---------------------------------------------------------------- warm-ups
M("upper_warm", "Upper body warm-up", "warm", [
    "Band pull-aparts 2 x 15.",
    "Push-ups 2 x 10.",
    "Scap pull-ups x 8.",
    "Then 2 or 3 lighter build-up sets of your first lift.",
], feel="Shoulders warm and loose.", fix="Cold gym: add 3 minutes on the arm bike first.")

STRETCH_NOT_YET = [
    "Outer thigh stretches, like the standing cross-leg lean",
    "Pigeon pose",
    "Deep squat holds",
    "Pulling your knee to your chest",
    "Hamstring stretches",
    "Butterfly stretch",
    "Couch stretch and other hip flexor stretches",
    "Foam rolling the side or front of the affected hip",
]

# ---------------------------------------------------------------- ladders and team sessions
M("run_step", "Running ladder step", "run", [
    "Do the step you are on. One step per session. The ladder is on the Plan tab.",
    "Run every other day.",
    "Move up only after a session inside your pain limit and a normal next morning. Some steps need two or three clean sessions.",
    "Pain above your limit, a limp, or the hip slipping or catching: stop, and repeat the last clean step next time.",
    "From step 5 on, finish with the easy runs.",
], feel="Easy and smooth.",
    fix="Worse the next morning: drop back one step for 2 to 3 days.", phase=2)

M("practice_step", "Practice ladder stage", "run", [
    "Stage 1: individual drills and stick work.",
    "Stage 2: team drills without contact.",
    "Stage 3: controlled contact, 1 on 1s at 80%.",
    "Stage 4: full practice.",
    "Move up one stage after a week of clean sessions at the stage you are on.",
], feel="No symptoms during practice or the next morning.",
    fix="Symptoms the next morning: go back one stage for a week.", phase=3)

M("team_cond", "Team conditioning", "run", [
    "Do the team session as the coach writes it.",
    "First week back: two thirds of the reps at 80 to 90% speed.",
    "Use their rule: stop any high speed rep when your mechanics break down.",
    "Tempo runs at 65 to 70%.",
], feel="Hard but smooth.", fix="Any hip pain above your limit: stop the sprints and tell the coach.", phase=3)

M("team_abs", "Ab finisher", "core", [
    "Phase 1 and 2: do the swap instead. Pallof press, side plank and front plank.",
    "Skip leg raises, sit-ups, V-ups, flutter kicks, bicycle crunches and mountain climbers until your doctor or physical therapist clears them.",
    "Phase 3: the team's finisher as written, once your therapist has cleared every move in it.",
], feel="Abs, with nothing at the front of the hip.", fix="Felt at the front of the hip: back to the swap.")
