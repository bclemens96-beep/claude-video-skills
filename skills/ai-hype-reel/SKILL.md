---
name: ai-hype-reel
description: Make a 30-second 9:16 photoreal AI hype reel starring real people (stills first, then Seedance 2.5 or MAGI-2 motion, cut on the hit in ffmpeg, two human text cards, real Foley, phone-safe mix).
---

# AI hype reel (30 s, 9:16)

The working recipe behind a 30-second boot camp reel: two real friends as recruits, a bulldog drill instructor, a licensed song, real field audio. Every frame is generated, then cut by hand.

## Before anything
1. Ask 3 questions: who is in it (get each person's consent for their face), the inside joke the reel is for, and the price cap. Suggested caps: $3 per job, $15 per day.
2. Pick the song first. The cut follows the song. Use a song you can license or add it later from the platform's own music library.
3. Write the two text cards now, in the voice of two friends texting, not a slogan. One at the open, one on the last shot, nothing in the middle.

## Lock the faces (paid: quote, then wait for a typed go)
4. Never put four full bodies in one still. Faces end up about 80 px wide and the video model melts them.
5. Make a hero bust and a 360 turnaround of each person, together at their real relative heights. Lock the wardrobe in words (for example: one camo pattern only, no rank, no extra insignia).

## Still, then motion
6. One still per shot with an image model (Seedream 5.5 class, about $0.03 for 2K 9:16). Say "camcorder" for a raw look. Never ask for readable text in the image; models garble it.
7. Animate that still. Prompt starts with "starts on @Image1", 5 s, 9:16, native audio OFF (generated audio sounds like bubbles).
8. Route around filters: if one model blocks weapons, striking or gas masks, send those shots to another model instead of rewording forever. Note which model did which shot.
9. Reject bad stills before animating them (extra limbs, smiles, buddy poses, eye contact with the camera).

## Cut (free, ffmpeg)
10. Never use t=0. Watch all 5 s and cut on the collision, snarl or throw, not the wind-up. Most beats are 1.2 to 1.6 s.
11. Falling things only move forward in time: throw, then fall.
12. Concat to 1080x1920, 24 fps. Burn the two text cards last (ASS subtitles work well, with an emoji font fallback).
13. An AI grader can suggest where the hit is, but the editor makes the cut. Ignore a grade that calls moving clips "stills".

## Sound
14. Real field audio beats TTS every time. Computer voices read as fake.
15. Spot effects only while their source is on screen (rotor only while the helicopter is in frame).
16. Sync any bark, shout or impact to the frame the mouth opens or the hit lands, not to the clip's first frame. Say so honestly if a sync is off.
17. Compressor, limiter, then `loudnorm=I=-16:TP=-1.5:LRA=11`. Put the violence in the sound, not in clipping.

## Deliver
18. Export two files: the full mix, and a version with no music bed (Foley only) so the song can be added from the platform's own music library.
19. Score it out of 10 against these rules before showing anyone. Fix anything under 8.
20. Log every prompt, model, cost and the trim window used for each shot.

## Don'ts
- No recruiter slogans ("YOU WERE THERE"). Kill any text that sounds like a bumper sticker.
- No gleeful summit handshakes or smiling buddy poses: candid, miserable or thousand-yard only.
- Don't hold full 5 s clips; it drags.
- Don't publish anyone's face without their OK, and don't upload family photos to a model without consent.
