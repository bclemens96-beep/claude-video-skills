---
name: camera-reference-shots
description: Plan and build camera reference videos and Seedance camera prompts as timed beats (Dan Kieft Blender method) using a Blender camera-moves add-on.
---

# Camera reference shots (Seedance)

Use when a shot needs a precise camera move: chases, fly-throughs, orbits, POV runs, whip pans. Seedance copies a reference video's camera exactly, so build the camera in Blender instead of describing it in words. Method credit: Dan Kieft's Blender camera-reference approach.

## What you need
Blender (or `bpy` in Python) and a small camera-moves add-on that can add stand-in blocks, build a camera path from beats and export a clay-look reference. The function names below (`shots.add_stand_in`, `shots.build_shot`, `sfy_camera.build_move`, `sfy_camera.export_reference`) are from the SFY Camera Moves add-on; any add-on or script that does the same jobs works.

## Method
1. Write the shot as ONE continuous camera split into timed beats. Each beat has seconds, who (or the whole group), framing (WIDE/FULL/MEDIUM/CLOSE/EXTREME), angle (TOP_DOWN/HIGH/EYE/LOW/GROUND), side relative to travel (FRONT = tracking backwards, FRONT_34_L/R, SIDE_L/R, BEHIND), smooth or whip, and an optional dialogue note.
2. Every character is a colored stand-in block at the right scale (`shots.add_stand_in`). Keep each character's color the same across shots.
3. Build with `shots.build_shot(...)` (or the single moves with `sfy_camera.build_move`), then `sfy_camera.export_reference(...)`: 480p, 24fps, clay look, overcast sky.
4. Match the Seedance duration to the reference length exactly.
5. Paste the generated shot card. It starts `@Video1 is the camera reference: use its camera angles, framing and continuous camera path only`, lists each beat with its seconds, and ends with the block-to-character mapping ("the blue figure is Dan"). Add character sheets and location stills as image references.

## Running Blender in the cloud
`pip download bpy` (about 430MB wheel) into a venv, plus `apt-get install libegl1 libegl-mesa0 libgl1-mesa-dri`. Rendering takes about 0.25s a frame on a CPU. Use `ffmpeg -nostdin` inside loops.

## Rules
No paid generation without the director's written yes naming the run and price. 480p film look standard. Check contact sheets for a camera inside objects or framed on the back of a character before sending.
