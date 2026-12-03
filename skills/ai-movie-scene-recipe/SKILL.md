---
name: ai-movie-scene-recipe
description: Make a short AI movie scene or parody starring real people (Seedance 2.5 via Tein, blockout editor, cut sheets): story, camera, props, dialogue, checks, edit and spend rules.
---

# AI movie scene recipe

The method behind a short movie-parody video with real people, a planned camera and spoken lines. It works for any business or project. For the editor's install, safe mode and key handling, use the tein-blockout-editor skill.

"The director" below means the person you're making the film for. Ask them before every paid step.

## 1. Story
- Shape: hook at the peak conflict, then a quick setup, conflict, progression, a second conflict, and a payoff that resolves the hook. Never lift a movie scene literally; borrow the film's iconic ideas instead.
- Something new happens every 3 seconds. The whole film runs under 60 seconds.
- Format: vertical 3:4 or 9:16, 480p, 35mm film look (grain, halation, practical lights). Upscaling is an optional extra.
- Get the director's OK on the beat plan before any paid render.

## 2. Cast and sets
- Cut sheet per real person, made from their REAL photos with Seedream image_to_image (about $0.05). Layout: 3/4 face, faceless full body front, back. Grey background.
- Never build a face from another generated still, and never pass someone else's photo unblanked.
- Lead character: one approved hero still in costume. Redo it until it's right before any video uses it (clothes worn properly, no stray props).
- Written consent for every real face. Tein bans real faces without it. Save the yes texts.
- Describe the place in words. Keep sets coarse. One location per gen when possible.

## 3. Plan in the blockout editor (free)
- Build a coarse gray set. People are limbless PILLS, never bodies, because Seedance copies body motion stiffly.
- One gen is at most about 28-30 seconds of reference. A film is 2 to 4 gens joined at planned seams.
- Render the gray preview at the FINAL aspect ratio. The editor's own Generate button sends 16:9, so send the vertical version yourself.
- Put every action, line, prop and reference into the editor notes BEFORE any paid send. Then run the free dry run, which shows the exact request and price.
- The director watches the gray preview and gives notes. Loop until they say go.

## 4. Camera direction Seedance follows
Works:
- One calm camera move per shot: slow dolly, gentle handheld follow, or a crane up.
- Hard cuts only where the shot changes. At most one big flourish per gen (a crane over the rooftops, or riding a phone wire).
- POV characters made clear with their own hands and feet in frame.
- Key lines spoken in a close-up FACING THE LENS, over the other person's shoulder.
- Each important person introduced close to the lens, lit, for about 2 seconds, with their own small action (gloves, coin flip, tie).

Fails:
- Time-jump pans (look away, look back, and she's somewhere else).
- Chains of zoom-in and zoom-out reaction shots.
- Crowds shuffling around the lead.
- Important people kept small and far away.

## 5. Props and paper (the biggest failure source)
- NEVER pass a readable document image as a reference. Seedance copies it literally, and then it floats, teleports or leaks into later shots.
- Paper is "a plain cream sheet with a few faint, tiny, unreadable lines". Real text (license numbers, notices, names) goes on in the edit as an overlay. For an overlay surface, ask for BLANK paper.
- Keep props minimal, and only in the hands that need them. Ban leftovers from earlier takes by name ("no hammer").
- Write "clean ground, no broken glass, no debris". Shards look CGI.
- A two-handed tear works. Slicing with a hat or blade doesn't.
- Give each helper a job that shows whose side they're on.

## 6. Dialogue
- Exact-words block with timings, at about 2.5 words per second. Add "no other words from anyone, nobody reads papers aloud". Without a line, the model invents gibberish.
- Aim every line at the RIGHT person: the threat goes to the villain, and the good news goes to the client, followed by keys and a hug.
- A tone switch (intense, then charming) reads well.
- Spell names and brands the way they sound (for example "Quick Fix" for a brand written "Kwik Fix").
- Use the person's real voice clip as the audio reference.
- To change a voice, re-prompt the whole shot. Never pitch-shift, and never dub over an on-camera speaker.
- A short ending gen (about 10 seconds) can start from the previous gen's last frame. It holds the call to action plus a signature line.
- End every gen on a 1-second hold so the cuts aren't abrupt.

## 7. Render and check
- Draft on Tein Seedance 2.5 multi_reference at 480p, with the face setting on.
- Cost is about $0.075 per billed second, where billed seconds = reference length + output length. A 28 s take is about $4.20, a 12-14 s gen about $1.80-2.10, and a 10 s first-frame ending about $1.50 (measured Nov 2026). Re-check prices before quoting.
- Chain gens by passing the previous take's real last frame as the first frame.
- After every render, check before reporting:
  1. Make a 2-frames-per-second contact sheet with timestamps.
  2. Make a word-timed transcript (faster-whisper).
  3. Name each miss with its timestamp.
- Watch it frame by frame yourself before the director does. Ask before re-rendering anything they might want to keep; sometimes the "interesting mistakes" are keepers.
- If an upload fails, shrink large reference images. Blocked or failed jobs cost nothing.

## 8. Edit
- Name pills on dark frosted glass (Inter SemiBold) and yellow subtitles.
- Overlay the text on blank paper.
- Keep the real clip sound effects, plus one quiet continuous bed underneath. Level the voice so it's always loudest, and keep jumps at cuts under 6 dB.
- Crop small glitches and trim to under 60 seconds.
- End card and narrator if the project uses them.

## 9. Working with the director
- One combined message per result, with every ask clearly marked.
- Set spend limits up front (for example $3 per job and $15 per day). Ask before going over either, and report each run and its cost.
- Every paid run starts from the director's own typed go.
- Nothing goes to a client or to the people in the video without the director's yes.
