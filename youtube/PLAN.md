# Sweashika Updates: Plan to Monetization (27 Nov to 31 Dec 2026)

## 1. The honest math first

| Goal | What it needs in 34 days |
|---|---|
| 4,000 public watch hours | about **118 hours/day**, or roughly 1,750 long-video views a day at a 4-minute average view |
| 1,000 subscribers | about **30 new subs/day** |

For a small channel, 4,000 hours in 34 days is very hard. Subscribers are realistic if a few Shorts take off. Two facts that take the pressure off:

* **Watch hours are counted over a rolling 12 months.** Hours you earn in December keep counting in January, February and later. Missing 31 December doesn't reset anything. Keep going.
* **There are other routes into the YouTube Partner Program.** Check them in **YouTube Studio → Earn**, because the thresholds change:
  * 1,000 subs + 4,000 long-form watch hours (12 months), which earns ad revenue
  * 1,000 subs + 10 million Shorts views (90 days), which earns ad revenue
  * Lower tier (in many countries, including India): 500 subs + 3 uploads in 90 days + either 3,000 watch hours or 3M Shorts views. This unlocks memberships, Super Thanks and Shopping, but not ads.

**Realistic December target:** 500+ subs and 1,500 to 3,000 watch hours, so you can pass the lower tier and then full YPP early in 2027. If things go well, you'll get there sooner.

## 2. Rules so the channel actually gets approved

YouTube's monetization review rejects **"inauthentic / mass-produced / repetitive" content**. That's the big risk for faceless channels. To stay safe:

1. **Use your own voice.** Record the voiceover script (included for every Short) on your phone. A real Telugu/English voice is the single biggest upgrade, and it makes the content clearly yours.
2. Every video should teach or show something new, not just reuse clips or stock footage with no commentary.
3. **Never** buy subscribers or views, use "sub4sub" groups, or ask friends to loop videos. YouTube removes these and they can get the channel rejected.
4. Don't use copyrighted movie clips or songs. Use the YouTube Audio Library or YouTube Shorts sounds.

## 3. Strategy: Shorts bring subscribers, long videos bring watch hours

**Shorts don't count toward the 4,000 hours.** So the system is:

* **2 Shorts every day** (1 Telugu + 1 English), to get discovered and gain subscribers
* **2 long videos every week (8 to 12 minutes)**, to earn watch hours
* Link every Short to a related long video (in Studio: *Related video* field). This is how Shorts viewers turn into watch hours.
* **1 live stream every weekend (60 to 90 minutes)**, like a Q&A, quiz or study-with-me. Public live streams count toward watch hours.

### Content pillars (mix of all, as you wanted)
| Pillar | Telugu | English |
|---|---|---|
| Amazing facts / science | అద్భుత నిజాలు, సైన్స్ నిజాలు | Amazing Facts |
| Motivation / habits | మోటివేషన్ | Self-improvement |
| Tech and phone tips | టెక్ టిప్స్ | Tech & Health |
| Money basics | డబ్బు టిప్స్ | Money Tips |

Run the pillars for 2 weeks, then check **Studio → Analytics → Content**. Do **more of whichever pillar and language gets the most views and subscribers**, and cut the weakest one.

## 4. Videos ready now (in `videos/`)

These are 1080×1920 vertical, 24 to 34 seconds long, with on-screen text, a progress bar and an end card. **The audio is silent on purpose.** Before uploading, open each one in CapCut or VN, record the voiceover from `shorts.json` (the `"voiceover"` field), and add low background music.

| File | Lang | Upload title |
|---|---|---|
| s01_honey-never-spoils-te.mp4 | TE | 3000 ఏళ్ల తేనె ఇంకా తినొచ్చు! \| Honey Never Spoils #shorts #telugufacts |
| s02_octopus-3-hearts-en.mp4 | EN | Octopus Has 3 Hearts & Blue Blood?! #shorts #facts |
| s03_one-percent-better-te.mp4 | TE | రోజుకు 1% మారితే జీవితం ఎలా మారుతుంది? #shorts #telugumotivation |
| s04_20-20-20-eye-rule-en.mp4 | EN | Phone Eye Strain? Try the 20-20-20 Rule #shorts #tech |
| s05_stomach-acid-te.mp4 | TE | మన కడుపు తనను తానే ఎందుకు జీర్ణం చేసుకోదు? #shorts #telugufacts |
| s06_rule-of-72-en.mp4 | EN | When Will Your Money Double? The Rule of 72 #shorts #money |

**Description template (paste and edit):**
```
<one line about the video>
Full video 👉 <link to related long video>
Subscribe for daily facts, tech tips & motivation in Telugu and English.
#shorts #telugu #facts #sweashikaupdates
```

**To make more Shorts:** add a new entry to `shorts.json` (copy an existing one) and run `python3 make_shorts.py s07`. You can also ask me for the next batch.

## 5. Long videos to make first (these earn the watch hours)

Compilation videos are the fastest win. They reuse your own Short scripts, expanded with more detail and your voice.

1. **"30 అద్భుత నిజాలు మీకు తెలియనివి | 30 Amazing Facts in Telugu"** (10 to 12 minutes). Expand facts like honey, the stomach and the octopus, about 20 seconds each.
2. **"The Rule of 72 and Compounding Explained: How Money Really Grows (Telugu)"** (8 to 10 minutes). Cover the Rule of 72, 1% daily growth, inflation, and a simple SIP example. Add a "Not financial advice" note.
3. **"15 Phone Settings You Should Change Right Now (Android)"** (10 minutes), screen-recorded on your own phone. This is very searchable.
4. **"రోజుకు 1% మార్పు: 7 అలవాట్లు మీ జీవితాన్ని మార్చేస్తాయి"** (8 to 10 minutes). Habits, with a short real example for each.
5. **"50 Amazing Facts About the Human Body"** (English, 12 minutes)
6. **"Study With Me: 2-Hour Pomodoro (50/10) with Calm Music"**. Long watch time per viewer, good during December exam season. Do it as a **live stream** first, then it stays as a video.

Long-video checklist: hook in the first 10 seconds ("By the end of this video you'll know…"), chapters in the description, an end screen pointing to another long video, and a custom thumbnail with 3 to 4 big words and a high-contrast colour.

## 6. Day-by-day calendar

| Dates | Shorts (2/day) | Long videos | Live |
|---|---|---|---|
| 27 to 30 Nov | Upload s01 to s06 (voice added). Set channel banner, About text, and playlists (Telugu Facts, English Facts, Tech Tips, Money, Motivation) | Script and record Long #1 | — |
| 1 to 7 Dec | Batch 2 (ask me for 14 new Shorts) | Long #1 (Tue), Long #2 (Fri) | Sat: live Q&A / facts quiz |
| 8 to 14 Dec | Batch 3, more of the best pillar | Long #3, Long #4 | Sat: Study With Me (2 hours) |
| 15 to 21 Dec | Batch 4 | Long #5, plus a Shorts compilation (10 minutes) | Sat: Study With Me |
| 22 to 31 Dec | Batch 5. Year-end topics: "2026 lo top tech", "New Year resolutions that actually work" | Long #6 + "Best of 2026 facts" compilation | 31 Dec: New Year live countdown |

**Every day (15 minutes):** reply to every comment within the first hour (this boosts reach), pin a question comment, and check which Short got the best "viewed vs swiped away" rate.

**Best upload times** (Indian audience): Shorts at 7 to 8 AM and 7 to 9 PM, long videos at 6 to 7 PM. Use Studio → Analytics → "When your viewers are on YouTube" once you have data.

## 7. Weekly check (every Sunday)
* Subscribers gained this week, and the watch hours shown in Studio → Earn
* The top 2 Shorts: make 2 follow-ups on the same topic ("Part 2" works very well)
* The weakest pillar: drop it or change the hook style
* Send me your numbers and I'll adjust the plan and generate the next batch.
