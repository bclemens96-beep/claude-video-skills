---
name: photo-memory-film
description: Turn a family's real photos into a short memory film (stills-first Seedream/Seedance, real-photo prints, casual narration, subtitles, end card).
---

# Photo memory film

What a finished film is: a 50-60 s, 3:4, single continuous video. Each shot is a handheld "someone's phone" move that lands on a real photo. The shot then shrinks into a white-bordered print with a short caption. After that comes a ~15-20 s behind-the-scenes montage, one casual voice-over, typewriter subtitles, and an end card for your site.

"The director" below means the person you're making the film for, usually the family member who owns the photos.

## Who does what (if you split the work)
- One session talks to the director, writes scripts, records the voice-over and keeps the checklist. It is the ONLY voice to the director.
- A session on the director's own computer does the renders, overlays, ffmpeg and uploads. It renders and reports back. It never pitches options or scripts and never generates audio.
- API keys live only on that computer. Never print, paste or store them.

## Hard rules
- Never invent people or events. Every visible person is a real person with a reference photo. Unknown people keep their faces turned away or stay out of frame. Only show what really happened.
- Get consent for real faces. AI content gets disclosed. Nothing is published or sent to anyone without the director's yes.
- Paid steps need the director's own yes naming the action and the price. A yes to one step doesn't cover the next. Quote first.
- Spatial truth: match the real layout from the photos (for example, tree on the right, sunroom on the left) and lock it in a yard map.
- Use the spelling of names exactly as the family gives them. Ask if unsure.

## Steps
1. Collect photos and the story. Pick 3-5 key real photos in time order. Restore and upscale them without changing anyone (~$0.03 each).
2. Cast roster. List everyone in frame and ask for a clear face photo of each. Make gray 3-view cut sheets with one locked template. If a generated face misses, paste the real face crop into the head panel.
3. Set and props. Make gray sheets for key objects (tree, rooms, props, ground materials) plus a yard map. Keep them consistent in every shot.
4. Camera plan (free). Block each shot in a 3D blockout editor with colored pills. Default move: start low (feet), rise to the face, then back off into the EXACT framing of the real photo. Check that the final frame matches the photo side for side before paying.
5. Stills first. Make a Seedream still per shot from cut sheets + real face crops + set refs (~$0.07). Get the director's OK on the still.
6. Shot. Make a Seedance shot from the approved still at 720p (~$0.35/s), 4-6 s, trimmed to what the beat needs. Put the look IN THE PROMPT: warm single key light, soft deep shadows, warm skin, 35mm grain, halation. Camera: handheld smartphone at chest height, natural hand jitter, slight drift, no gimbal or dolly. Name specific details (for example, a visible fresh bite and chewing). Ambient sound only, no dialogue.
   - Don't use first/last-frame photo morphs for people. They gave uncanny faces and wrong direction. Seedance first_n_last mode also rejects reference_image.
7. Real-photo print beat. Each shot lands on its real photo, shrinks into a white-bordered print with a caption ("The real moment. OCTOBER 2014"), and holds about 1 s. Keep holds short.
8. Assemble as a light overlay layer (HyperFrames or similar) over ONE continuous video, never split panels. Optional sky-view drone opener. Leave name tags off unless asked.
9. Behind-the-scenes montage (~15-20 s): real photos, then cut sheets, prop sheets + yard map, pill blockouts playing, failed tries stamped with a red X, then back to a real print.
10. Narration. Write ONE continuous casual voice-over, not moment-by-moment (that reads as corny). Part 1 is the story. Mentioning loved ones who are gone once, casually, is fine; no breathy sadness. End on wanting to save more memories. Part 2: "Here's how it came together..." over the montage. Show the director the text before recording.
    - Record with ElevenLabs eleven_v4 in the narrator's cloned voice (with their consent). Opening tag: [warm, relaxed, casual, conversational, normal speaking volume, like telling a friend, no whispering]. Add light tags like [smiling] or [light laugh]. multilingual_v2 sounds flat and soft/whisper tags come out too quiet. Make one run with 2 takes (~1,000 credits each). Never re-run to retry.
11. Mix. Split the voice at the pause before part 2. Part 2 starts with the montage about 1 s after part 1 ends; trim print holds so there's no dead air. Duck ambient about 12 dB and don't boost the voice.
12. Typewriter subtitles. Time them from local faster-whisper word stamps. Use the script text exactly, without the bracket tags. Lower third, 1-2 lines, warm white with a soft shadow.
13. End card, 4-5 s: live capture of your site's home page in a browser frame with a slow scroll, plus a short call to action. Ambient fades out.
14. Export and verify: H.264 yuv420p + AAC, -movflags +faststart. Write to a temp name, rename after a clean exit, then run `ffmpeg -v error -i f -f null -` (a truncated file once broke delivery).
15. Deliver where the director asked (a shared Drive folder works well; a lighter ~6 MB copy is fine under upload caps) and post the link.

## Spend reference (2026-11)
A first full film cost about $21 in Seedance/Seedream and about 8,800 ElevenLabs credits while learning. Done right the first time: about $10-15 and about 2,000 credits.
