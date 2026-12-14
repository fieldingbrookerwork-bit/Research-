"""Food, supplements, recovery, trip rules and the lock-in system.

Fact-checked 14 Dec 2026 against the cited papers and USDA food values.
"""

FOOD_TARGETS = [
    ("Until the doctor agrees to a cut", "3,500", "220 g", "about 440 g", "about 95 g"),
    ("Not running, after the doctor's yes (Phase 1)", "3,250", "220 g", "about 380 g", "about 95 g"),
    ("Running again (Phase 2 training days)", "3,550", "220 g", "about 445 g", "about 100 g"),
    ("Full training (Phase 3 training days)", "3,700", "220 g", "about 470 g", "about 105 g"),
    ("Rest days in Phase 2 and 3", "3,250", "220 g", "about 380 g", "about 95 g"),
]

FOOD_RULES = [
    "The cut starts only after the doctor has read the X-ray and says a small cut is fine. Until then eat about 3,500 and hold your weight.",
    "If the doctor finds a bone or growth plate problem, or you need surgery or crutches, stay at about 3,500 until you are cleared. Healing comes first.",
    "Goal once the cut starts: your 7-day average weight drops 0.5 to 1 lb a week, and your waist comes down.",
    "Too slow: if your weight average and your waist are both flat for three weeks, go to 3,000, and only with your doctor's or dietitian's okay. If your waist is shrinking, change nothing. You are still growing, and growing adds weight. 3,000 is the floor while you are not running.",
    "Too fast: losing more than 1 lb a week two weeks in a row, add 300. Fast loss costs muscle.",
    "Any two of these, add 300: tired all the time, getting sick, lifts stalling, moody, sleeping badly.",
    "Once you are running fully again, never average under 3,500. In season, eat to hold your weight.",
    "Protein: about 40 g at each of 5 meals. That is what holds muscle while you lose fat.",
    "Carbs go around training. Never cut the meal before or after a session.",
    "Fat stays at about 95 g, and never under about 75 g. In studies of adult men, very low fat diets (about 20% of calories) lowered testosterone a little. Nobody has tested this in teenagers.",
    "Everything on the supplement list counts. Collagen in 6 oz of orange juice is about 140 calories.",
    "Fluids: about 100 to 130 oz a day, more on hard or hot days. 16 oz on waking and 16 oz with every meal. Pale yellow urine means you have had enough. Save electrolyte drinks for long, sweaty sessions and tournament days.",
    "Weigh your food on a scale for the first week. Eyeballing usually means eating more than you think.",
    "A parent sees your numbers every Sunday.",
    "If you start skipping meals, feeling guilty about food, hiding what you eat, or letting the scale set your mood, stop weighing and tell a parent and your doctor.",
    "Ask the doctor to refer you to a sports dietitian to check these numbers.",
]

FOOD_CUTS = [
    ("After lifts", "One scoop of whey in water instead of 16 oz of chocolate milk plus whey. Saves about 320 calories."),
    ("Dinner", "Drop the extra cup of rice from the event days. Saves about 200."),
    ("Snacks", "No between-game style snacks on days you don't play."),
    ("The daily shake", "The 850 calorie bulking shake is off while you are not running."),
]

SAMPLE_NOTE = ("Both days are the 3,250 version. Until the doctor agrees to a cut, add about 250 calories to either one: "
               "one more cup of rice and a piece of fruit, or a bagel.")

SAMPLE_DAYS = [
    {
        "title": "Sample day 1: team lift at 6:30",
        "total": "About 3,250 calories, 235 g protein, 370 g carbs, 90 g fat",
        "meals": [
            ("7:00 breakfast", "3 eggs plus 1/2 cup egg whites, scrambled in a nonstick pan with no butter or oil. 3/4 cup oats (dry measure) cooked in water. 1 banana. Creatine 5 g.", "610 cal, 41 g protein"),
            ("12:00 lunch", "Two turkey sandwiches: 6 oz deli turkey total, 1 slice cheese, half an avocado, 4 slices whole wheat bread. An apple and 1 oz pretzels.", "900 cal, 56 g protein"),
            ("3:30 after school", "2 slices toast with 2 tbsp peanut butter. 1 scoop whey in water.", "470 cal, 40 g protein"),
            ("5:30 before the lift", "Collagen 15 g in 6 oz orange juice.", "140 cal"),
            ("7:45 dinner", "6 oz chicken breast (cooked weight), 1.5 cups rice, 1 cup broccoli, 1 tbsp olive oil.", "760 cal, 63 g protein"),
            ("9:00 before bed", "1.5 cups plain nonfat Greek yogurt, 1 cup berries, 1 tbsp honey.", "350 cal, 36 g protein"),
        ],
    },
    {
        "title": "Sample day 2: session after school",
        "total": "About 3,300 calories, 235 g protein, 375 g carbs, 90 g fat",
        "meals": [
            ("7:00 breakfast", "A bagel with 1 tbsp jam. 3 eggs plus 1/2 cup egg whites scrambled with 1 slice cheese. An orange. Creatine 5 g.", "760 cal, 49 g protein"),
            ("12:00 lunch", "Burrito bowl: 5 oz chicken (cooked weight), 1.5 cups rice, 1/2 cup black beans, half an avocado, salsa, lettuce.", "800 cal, 60 g protein"),
            ("2:30 before the session", "Collagen 15 g in 6 oz orange juice.", "140 cal"),
            ("5:00 after the session", "Shake: 1 scoop whey in 12 oz 1% milk, 1 banana, 1 tbsp peanut butter.", "475 cal, 41 g protein"),
            ("7:00 dinner", "6 oz salmon (cooked weight), a large baked potato, 1 cup broccoli, a side salad with 1 tbsp olive oil.", "830 cal, 50 g protein"),
            ("9:00 before bed", "1.5 cups plain nonfat Greek yogurt, 1/2 cup blueberries, 1 tbsp honey.", "305 cal, 36 g protein"),
        ],
    },
]

FOOD_SWAPS = [
    ("Protein, about 40 to 50 g each, cooked weights", "6 oz chicken breast, 6 oz 93% lean beef, 7 oz salmon, 8 oz deli turkey (check the label for 10 g per 2 oz, and it is salty), 2 cups nonfat Greek yogurt, 1.75 cups low-fat cottage cheese, 3 eggs plus 1 cup egg whites, 2 scoops whey."),
    ("Carbs, about 45 g each", "1 cup cooked white rice, 2 oz dry pasta (about 1 cup cooked), 1 potato of 7 to 8 oz, 3 slices bread, 3/4 cup dry oats, 2 small bananas. A regular bagel is about 55 g. A large potato is about 63 g."),
    ("Fats, 12 to 15 g each", "1 tbsp olive oil, half a large avocado, 1.5 tbsp peanut butter, 1 oz almonds, peanuts or mixed nuts."),
    ("Free foods", "Vegetables, salad, salsa, mustard, hot sauce, berries by the handful."),
]

EATING_OUT = [
    "Order double lean protein, one carb, and vegetables. Water or a zero-calorie drink.",
    "Skip fried food, creamy sauces and sugary drinks. Those are where restaurant calories hide.",
    "Burrito bowl place: double chicken, rice, black beans, salsa, lettuce. Skip the sour cream and chips.",
    "Chicken place: grilled nuggets or a grilled sandwich with fruit, not fries.",
    "Holiday meals: protein first, then vegetables, then one plate of the good stuff. One dessert, and enjoy it.",
    "Check the restaurant's nutrition page for real numbers.",
]

# name, dose, when, why
SUPP_CORE = [
    ("Creatine monohydrate", "5 g every day, rest days included", "Any time, with water or a meal",
     "The best-studied supplement for strength and muscle in adults. There are no safety studies in healthy teenage athletes, and the American Academy of Pediatrics advises against it under 18. The sports nutrition society accepts it for teenagers in serious supervised training who eat well and stay at this dose. Your parents and doctor decide. In two leg studies it did not slow muscle loss in a cast. In one of them it sped up the regain once training restarted. Tell the doctor you take it before any blood test: it can raise creatinine and make a kidney test look off."),
    ("Whey protein", "1 scoop, about 24 g", "Whenever a meal is short on protein",
     "It fills gaps. Food comes first."),
    ("Vitamin D3", "1,000 IU a day through winter", "With a meal",
     "Bone and muscle both need it. In winter you are indoors and covered up, so you make less. No test is needed for this dose, and the upper limit at your age is 4,000 IU. If a blood test is low, the doctor sets the dose."),
]

SUPP_SMALL = [
    ("Collagen with vitamin C", "15 g collagen in 6 oz orange juice", "45 to 60 min before a lift",
     "In adults it may help tendons adapt to heavy lifting. Nobody has tested it in teenagers or for hip problems. It does not count toward your 220 g of protein. It does count toward calories: about 140 with the juice."),
    ("Fish, or fish oil", "Fish first: salmon, sardines or trout twice a week. If you don't eat fish, 1 to 2 g of EPA plus DHA a day", "With a meal",
     "Read the label for EPA and DHA, not total oil. In one small study, young women who took 5 g a day for four weeks before a leg brace lost less muscle. That is more than double this dose, and your leg is not in a brace. Tell the doctor you take it, and stop before any surgery if the surgeon asks."),
    ("Protein before bed", "30 to 40 g from food you already count: 1.5 to 1.75 cups Greek yogurt or cottage cheese", "30 to 60 min before bed",
     "It is your bed snack, not an extra. In a 12 week study, young men given 27.5 g of protein before bed gained more muscle and strength than men given a drink with no protein. They also ate more protein in total, so the timing may not matter."),
    ("Coffee, only if you already drink it", "One small cup: 8 oz brewed at home, about 100 mg. A 12 oz mug or a coffee shop medium can be two to three times that", "Mornings only, so Saturday lifts",
     "It may help you feel alert. Studies that found a strength boost used three to six times this dose, which is too much for you. Pediatricians say less caffeine is better for teenagers and set 100 mg a day as the most. Skipping it costs you nothing. No energy drinks or pre-workouts."),
    ("Magnesium", "Food first: nuts, beans, whole grains, greens", "",
     "The sample days already give you over 600 mg, and you need 410. Skip the pill unless the doctor suggests it. If you take one: 200 mg of elemental magnesium, never more than 350 mg a day from pills."),
    ("Yogurt or kefir every day", "One serving", "Any meal",
     "Good food: protein and calcium. Some trials of specific probiotic strains in athletes found fewer colds, but pooled results show only milder symptoms, and plain yogurt was not what was tested."),
]

SUPP_LATER = [
    ("Beetroot juice", "One shot a day (300 to 560 mg of nitrate, check the label) for the two or three days before a game, the last one 2 to 3 hours before it", "Game weeks, once you are playing",
     "A small effect on team sport tests when taken for a few days. A single shot on game day has not shown a clear effect. Try it before a practice first."),
    ("Tart cherry juice", "8 oz twice a day, or 1 oz of concentrate twice a day", "Tournament weekends only, from four days before through the last game",
     "May help strength come back faster between games. Results on soreness are mixed. 16 oz is about 320 calories, so count it as carbs. Not during training blocks: it might blunt the training effect, though nobody has shown that for cherry juice."),
]

SUPP_SKIP = [
    "Pre-workouts and energy drinks",
    "Fat burners",
    "Beta-alanine: not studied in teenagers. In adults it helps hard efforts of 1 to 4 minutes, not short sprints, and only at 4 to 6 g a day. Wait until you are 18",
    "Testosterone boosters, ashwagandha and other hormone-acting herbs: not studied in teenagers",
    "BCAAs: pointless when you already eat 220 g of protein",
    "Glucosamine and turmeric for the hip: weak evidence",
    "Melatonin as a nightly habit",
    "Anything sold as anabolic, a prohormone or a SARM: banned and dangerous",
]

SUPP_RULES = [
    "Food, sleep and training do almost all the work at your age. Pediatric and sports dietitian groups say teenage athletes should meet their needs with food. Nothing on this list is required.",
    "Buy only products with the NSF Certified for Sport or Informed Sport label. Some supplements are contaminated with banned substances. That label lowers the risk of a failed drug test. It is not a guarantee. Check the batch number on the certifier's website.",
    "Go over this list with your parents and your doctor before you add anything.",
    "Ask for three blood tests at this week's visit: vitamin D, ferritin and a blood count. Take iron only if your ferritin is low.",
]

SUPP_SCHEDULE = [
    ("Breakfast", "Creatine 5 g, vitamin D"),
    ("45 to 60 min before a lift", "Collagen 15 g in 6 oz orange juice"),
    ("After training", "Whey, if your next meal is more than an hour away"),
    ("Before bed", "Your bed snack: 30 to 40 g of protein from yogurt or cottage cheese"),
]

RECOVERY = [
    ("Sleep 9 hours", "Lights out 9:45 on school nights. Same wake time every day, weekends included. Room cool and dark. Phone out of the bedroom and off an hour before. Five minutes of daylight after waking."),
    ("Why sleep ranks first", "In a small study with no comparison group, college basketball players who stretched their sleep ran faster sprints and shot better. In a two week diet study, ten adults given 5.5 hours in bed lost less than half as much fat, and more lean mass, than with 8.5 hours in bed."),
    ("No ice baths after lifting", "Cold water after strength training cut muscle and strength gains in a 12 week study. Save it for tournament weekends."),
    ("No routine ibuprofen", "High daily doses cut muscle gains in young adults in an 8 week study, and it hides the pain signal the plan runs on. Use it only as your doctor directs."),
    ("Heat", "After Gate 0: 15 minutes on the front of the hip before the daily hip block."),
    ("Sitting", "Hips higher than knees. Use a cushion in the car and on the plane. Stand up every 30 to 45 minutes. Don't cross your legs."),
    ("Sleeping position", "On the good side with a pillow between your knees, or on your back."),
    ("Naps", "20 to 30 minutes, before 3 PM."),
    ("No nicotine, no alcohol", "Both slow healing and wreck sleep."),
    ("Sick", "Fever or chest symptoms mean no training. Add 300 calories until you are well. Drink and sleep."),
]

TRIP_DECIDE = [
    "Plan not to ride. The trip comes two weeks into Phase 1. At that point this plan does not allow a bodyweight squat or a jog.",
    "You ride only if all four are true. The doctor who examined you has named the problem. Every scan they ordered has been read. They have said yes to snowboarding on these dates. You have passed the Phase 2 gate.",
    "Still waiting on an MRI or a diagnosis: that is a no. A growth plate, bone or cartilage problem: that is a no.",
    "Tell the doctor which foot you ride in front. Ask if that changes the answer.",
    "Not cleared: go on the trip and don't ride. After Gate 0, do the daily hip block and two upper body sessions in the hotel gym. One trip is not worth your spring season.",
]

TRIP_RIDE = [
    "Easy groomed runs only. No park, jumps, trees, moguls or powder.",
    "First day: 3 or 4 easy runs as a test. After that, half days of 2 to 3 hours.",
    "Ride every other day at most. Worse the next morning: you are done riding for the trip.",
    "Stop for the day at 2 out of 10, or at any snap, catch or slipping feeling. Stop near a lift so you can ride it down.",
    "Helmet, wrist guards and padded impact shorts.",
    "Strap in standing up, or kneeling and facing uphill. Don't sit on the snow and stand up from a deep squat. That is the deepest hip bend of the day.",
    "On the chairlift, rest the board on your free foot or the footrest so it doesn't hang and twist your front leg.",
    "Skate off the lift with short, gentle pushes.",
    "Before the first run: the daily hip block in the room, then a 5 minute walk in your boots.",
    "Walk only on cleared paths. Ice is a fall risk too.",
    "Falls are the risk you can't control. If you are falling a lot, you are done for the day.",
]

TRIP_TRAVEL = [
    "Aisle seat. Stand up every 30 to 45 minutes.",
    "Sit on a folded jacket so your hips are higher than your knees.",
    "About 8 oz of water per hour in the air. Mountain air is dry too: drink more than you think you need.",
    "Pack protein: jerky, whey in a shaker, turkey sandwiches, Greek yogurt.",
    "That week is a light week either way. See week 16.",
]

LOCK_IN = [
    ("Daily scorecard", "Five boxes: slept 9 hours, hit protein and calories, did the hip block (once Gate 0 is passed), did and logged the session, weighed in. Aim for 32 of 35 in a week."),
    ("Sunday review", "Ten minutes. Hip check, measurements, send the numbers, show a parent. I set the next week from them."),
    ("No maxing, no testing", "Your file shows the old pattern: testing maxes instead of training, and not logging. This block fixes both. Every set stops short, and every set is written down."),
    ("If you miss a session", "Never double up the next day. Pick the plan up where it is."),
    ("If a station is taken", "Do the next item and come back."),
    ("If the hip is worse in the morning", "Drop the newest thing you added and all loaded leg work for 2 to 3 days, and tell me."),
    ("If you want to test the squat", "Wait for Sunday."),
]

NEED_FROM_YOU = [
    "The date of your doctor appointment, what the doctor says, and whether an MRI is ordered.",
    "Your trip dates and where you are going.",
    "Your first day of high school practice or tryouts.",
    "Whether your gym has an arm bike, a lying leg curl, a leg extension, a trap bar, a sled and a pool.",
    "Your current working weights on bench, incline and chin-ups. If you don't know them, week 14 finds them.",
]

SOURCES = [
    "Kreider RB et al. 2017. International Society of Sports Nutrition position stand: safety and efficacy of creatine supplementation in exercise, sport, and medicine. J Int Soc Sports Nutr 14:18.",
    "Jagim AR, Kerksick CM. 2021. Creatine supplementation in children and adolescents. Nutrients 13(2):664.",
    "LaBotz M, Griesemer BA. 2016. Use of performance-enhancing substances. American Academy of Pediatrics clinical report. Pediatrics 138(1):e20161300.",
    "Carl RL et al. 2017. Promotion of healthy weight-control practices in young athletes. American Academy of Pediatrics clinical report. Pediatrics 140(3):e20171871.",
    "Desbrow B et al. 2014. Sports Dietitians Australia position statement: sports nutrition for the adolescent athlete. Int J Sport Nutr Exerc Metab 24(5):570-584.",
    "Mountjoy M et al. 2023. International Olympic Committee consensus statement on Relative Energy Deficiency in Sport (REDs). Br J Sports Med 57(17):1073-1097.",
    "Maughan RJ et al. 2018. IOC consensus statement: dietary supplements and the high-performance athlete. Br J Sports Med 52(7):439-455.",
    "Smith-Ryan AE et al. 2020. Nutritional considerations and strategies to facilitate injury recovery and rehabilitation. J Athl Train 55(9):918-930.",
    "Shaw G et al. 2017. Vitamin C-enriched gelatin supplementation before intermittent activity augments collagen synthesis. Am J Clin Nutr 105(1):136-143.",
    "McGlory C et al. 2019. Omega-3 fatty acid supplementation attenuates skeletal muscle disuse atrophy during two weeks of unilateral leg immobilization in healthy young women. FASEB J 33(3):4586-4597.",
    "Snijders T et al. 2015. Protein ingestion before sleep increases muscle mass and strength gains during prolonged resistance-type exercise training in healthy young men. J Nutr 145(6):1178-1184.",
    "Longland TM et al. 2016. Higher compared with lower dietary protein during an energy deficit combined with intense exercise promotes greater lean mass gain and fat mass loss: a randomized trial. Am J Clin Nutr 103(3):738-746.",
    "Garthe I et al. 2011. Effect of two different weight-loss rates on body composition and strength and power-related performance in elite athletes. Int J Sport Nutr Exerc Metab 21(2):97-104.",
    "Murphy C, Koehler K. 2022. Energy deficiency impairs resistance training gains in lean mass but not strength: a meta-analysis and meta-regression. Scand J Med Sci Sports 32(1):125-137.",
    "Whittaker J, Wu K. 2021. Low-fat diets and testosterone in men: systematic review and meta-analysis of intervention studies. J Steroid Biochem Mol Biol 210:105878.",
    "Guest NS et al. 2021. International Society of Sports Nutrition position stand: caffeine and exercise performance. J Int Soc Sports Nutr 18:1.",
    "Nedeltcheva AV et al. 2010. Insufficient sleep undermines dietary efforts to reduce adiposity. Ann Intern Med 153(7):435-441.",
    "Mah CD et al. 2011. The effects of sleep extension on the athletic performance of collegiate basketball players. Sleep 34(7):943-950.",
    "Roberts LA et al. 2015. Post-exercise cold water immersion attenuates acute anabolic signalling and long-term adaptations in muscle to strength training. J Physiol 593(18):4285-4301.",
    "Lilja M et al. 2018. High doses of anti-inflammatory drugs compromise muscle strength and hypertrophic adaptations to resistance training in young adults. Acta Physiol 222(2):e12948.",
    "Kemp JL et al. 2020. Physiotherapist-led treatment for young to middle-aged active adults with hip-related pain: consensus recommendations from the International Hip-related Pain Research Network, Zurich 2018. Br J Sports Med 54(9):504-511.",
    "van Dyk N et al. 2019. Including the Nordic hamstring exercise in injury prevention programmes halves the rate of hamstring injuries: a systematic review and meta-analysis of 8459 athletes. Br J Sports Med 53(21):1362-1370.",
    "Harøy J et al. 2019. The Adductor Strengthening Programme prevents groin problems among male football players: a cluster-randomised controlled trial. Br J Sports Med 53(3):150-157.",
    "Collins CL et al. 2014. Neck strength: a protective factor reducing risk for concussion in high school sports. J Prim Prev 35(5):309-319.",
]
