---
name: tiny-genius
description: Make the next Tiny Genius random-facts videos (vertical 2D explainers with narrator, sidekick, sound effects and captions) for TikTok, Instagram Reels and YouTube Shorts. Use when the user says "next 3 vids", "make more videos", names Tiny Genius, or asks to restyle one.
---

# Tiny Genius videos

Work in `reels/`. Copy the newest reel folder as a starting point; `reels/README.md` has the commands.

## Rules for every video
- 61 to 80 seconds. TikTok only pays for videos over 1 minute.
- **The hook is a question** ("Why do your ears pop on a plane?"). Question hooks beat statements on all three apps in the first nine videos.
- Accurate facts first, then jokes: a few silly beats, like the sausage-stylus one. Say "most", "about" or "roughly" when that is the truth.
- The narrator (cap, blue shirt) explains. The sidekick (red shirt) speaks 3 to 5 short lines, saying what the viewer is thinking.
- Give most lines a sound effect on the exact word. The engine adds whooshes and camera cuts by itself.
- `cover` repeats the hook and `question` asks viewers something easy to answer. Both show on the end screen; the last line uses scene `ask`.
- Do not repeat a topic. Done: plane windows, fake coins, microwave, headphones, blue sky, gloves on phones, onions, fridge, GPS, tickling, manhole covers, bread in the fridge, ice, ears on planes, bananas, cats landing on their feet, wrinkly fingers, the Pringles can burial, the carrot war trick, yellow stop signs, the emu war, why flamingos are pink, the man who sold the Eiffel Tower.

## Steps
1. `bash reels/tools/setup.sh` if the tools are not installed yet.
2. Write `script.json` (about 205 to 220 words) and one drawing function per scene in `render.py`.
3. Run `tts.py`, then read its "check" lines: they show words the speech checker heard differently.
4. Run `sheet.py` and look at the sheet. Fix overlaps, text past the card edge, and pictures that contradict the narration.
5. Render, then check length, 1080x1920, and that there are no silent gaps.
6. Add the caption, hashtags, YouTube title and pinned comment to `POSTING_KIT.txt`, and send the videos.

## Flashier style (HyperFrames)
`reels/cat/` is a full-screen version animated with HyperFrames, the free local tool. HeyGen's hosted compose tool refuses coding sessions.
1. In a scratch folder: `npm i hyperframes gsap --ignore-scripts`, and set `HYPERFRAMES_BROWSER_PATH` to the installed Chromium.
2. Write `script.json`, run `tts.py`, then `python tools/hf/build.py <reel> <path to gsap.min.js>` to mix the sound and write the timings. `tools/hf/base.js` holds the hosts, captions and end-card parts; `reels/fingers/` is the newest example (the cat reel has its own copy).
3. Draw the scenes in `scenes.js`. `draw(t)` must depend only on `t`.
4. `npx hyperframes lint <reel>`, look at stills, then `npx hyperframes render <reel> -f 30 -w 4 -o out.mp4`.

In a reel's `look.js`, `window.LOOK` can restyle a whole video (see `reels/carrots`: black and white except one color). Try one experiment like that per batch. To have the narrator, The Tiny Genius, really move, list recorded moves in `script.json` `"moves"` and draw him with `genius()` (see `reels/emu`).

Never buy views or followers. For the every-3-days run the user asked for: send them the 3 videos, then schedule them in Buffer at 6 PM New York time, never immediately. Outside that run, the user approves each post first.
