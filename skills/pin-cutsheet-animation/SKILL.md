---
name: pin-cutsheet-animation
description: Plan and build Zelva-style 2D-world/3D-camera animated Shorts: pins at exact seconds, character cut sheets, one camera move per clip, code retiming, measured QA.
---

# Pin + cut sheet animation

Method credit: MIRFAN Studios' Zelva tutorial (youtube.com/watch?v=CmMBSm2IFF4). Watch it first; these steps are the working version of its rules.

## Before anything
1. Name the real goal, then ask the 3 most important questions (story, cast, aspect ratio, budget). Don't execute yet.
2. Check each model you plan to use actually exists and has the features you need (timed multi-image refs, audio ref). Label each step as implemented, needs integration, or proposed.

## Plan (free, all in code)
3. Script at about 2.5 words a second. Change the angle about every 2 s.
4. Camera plan: one camera move = one clip. Use eye push-ins, top-down shots, over-the-shoulder shots, and pans between scenes. Never a dead camera.
5. Pin list per clip: (second, exact frame description). Action scenes get a pin every ~0.5 s. Write cause before effect in the prompt, with a pin on the exact moment.
6. Put the storyboard where the director can review it. They direct and clear it.

## Generate (paid: quote first, then wait for a typed go)
7. Cut sheet for each main character: front, side, 3/4, back on white.
8. Pin stills (copying a reference frame: "Redraw this exact frame. Clean and remove the captions."). Use the exact reference video only.
9. One video generation per camera move. Attach the pins and sheets (up to the model's limit), give each pin its second, and give the voice clip as an audio ref for lip sync.
10. Claude runs generation by API and files results into per-clip folders.

## Finish (code)
11. Find each pin inside its clip and retime so it lands on its exact second. Only drop or repeat real frames; never blend frames.
12. VO plus yellow phrase captions synced to words. End card.
13. QA by numbers: sharpness, motion amount against the reference, pin timing error in frames. Fix it if under 8/10.
14. Send for review. Afterwards, run a retro (what worked, what failed, what to automate) and log the prompts and costs.

## Don'ts
- Don't prompt a video model alone for the style (wobbly faces, random characters, uncontrolled camera).
- No 3D puppets or code-drawn characters as the final look; they read as cheap.
- Copying a reference is practice only. Publish only original stories.
