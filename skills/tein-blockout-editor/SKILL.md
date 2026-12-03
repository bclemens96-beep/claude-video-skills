---
name: tein-blockout-editor
description: Plan a Seedance 2.5 shot with an exact camera using Sirio Berati's 3D Blockout Editor (Tein): install, safe mode, pill stand-ins, prompt rules, costs.
---

# Tein blockout editor (Seedance 2.5 camera control)

Use when a shot needs a planned camera: a one-take, a chase, an orbit, cuts that land on a frame, or any shot the director wants planned in 3D before Seedance makes it. The editor is Sirio Berati's free Seedance 3D Blockout Editor (Apache-2.0). It runs in a browser on your own computer, renders a gray reference video, and sends through Tein only.

For Blender-built camera references, use the camera-reference-shots skill instead. The pill rule below applies to both.

## Get it

Download Sirio Berati's Seedance 3D Blockout Editor from its official release. If you're working with someone who already has it, ask them for the folder or zip.

## Install on a new computer

Needs Node 20 or newer, Chrome or Edge, and ffmpeg. Unzip, run `npm install` in the folder (one package, puppeteer-core, no browser download), then start it. Optional: Claude Code on that computer, which the editor calls to turn notes into a prompt.

## Start it

The default is paid mode: with a Tein key saved, Generate charges the Tein account. Start in safe mode unless the director said to send.

- Windows PowerShell: `$env:TEIN_SEND="0"; npm start`
- Mac or Linux: `TEIN_SEND=0 npm start`

Open http://localhost:5811. The page is on port 5811 and the local helper on 5812, both on this computer only.

## The Tein key

The account owner pastes it themselves in the editor's Connect Tein box. Never type, read, print or store it. The editor saves it in a config file in the user's home folder; do not open that file. The key never goes in chat, a repository or memory.

## Method

1. Read `skills/camera-control/SKILL.md` inside the editor folder before writing any prompt. Its `references/` and `docs/` folders hold the prompt blocks, the rules and the failure ladder.
2. Block the shot: coarse gray set, a striped pill for each person or product, a keyframed camera. Takes run up to about 30 seconds; a longer film is several takes joined at a planned seam.
3. Render the gray clip and check it: one video stream, no sound, 24 fps, under 29 seconds, the camera visibly moves. Look at the first, middle and last frames.
4. Write the prompt. The clip carries camera, framing, timing and positions only. Every action, expression, piece of clothing, prop and place detail goes in the words. Measure the pill's framing from the clip and write the numbers in.
5. Finish notes, dialogue and references in the editor before any paid send.

## Rules

- Pill, not body. Seedance copies whatever moves in the reference, so a mannequin or runner gives stiff motion. The limbless pill marks position, size and facing.
- Keep the set coarse. Detailed gray sets get copied as gray cubes.
- Describe the place in words first. One mood picture is a per-shot choice.
- No paid send without the director's own yes naming the action and the price. A yes to an earlier step is not a yes to the next. A queued job cannot be cancelled.
- Real faces need the person's consent.
- House standard: 480p with a 35mm film look, 9:16 for short form.

## Costs (measured 2026-11-17, check before quoting)

A 480p draft with a reference video is about $0.0755 per billed second, and billed seconds are roughly reference length plus output length: about $1.50 for a 10 second shot and $4.53 for a 30 second take. A Seedream picture is about $0.02 to $0.05. A final costs about 5 to 7 times a draft.
