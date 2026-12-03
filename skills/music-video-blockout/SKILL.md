---
name: music-video-blockout
description: Build a lip-synced 3D cartoon music video from one song in one pass, or a color-coded blockout of it for Seedance 2.5 video references.
---

# Music video from one song

Proven Nov 2026 on a 3:40 song with a female vocal: the full video was built in one pass with no paid services, 36 shots, and rendered on a home PC in 4 minutes. Two output modes:

- **Finished cartoon**: a toon look (round-head 3D rig, textured sets, depth of field), lip synced to the lead vocal.
- **Seedance blockout**: the same staging, camera and timing, but built to be a *reference* for Seedance 2.5: characters told apart by flat colors, plain real-world sets, one clip per shot plus a prompt sheet. Seedance then supplies the final look, so you model less in third-party apps.

Ask the client once, with a recommendation: which mode, vertical 9:16 or 16:9, who sings (read the vocal's pitch first; 10th percentile above ~190 Hz in the verses means a female lead), and any real people to resemble. Default: vertical, finished cartoon.

## What's included and what you bring

- Included: `scripts/mv_audio.py`, the audio spine (vocal stem, word times, per-frame mouth cues, loudness, beats). Free, open models only.
- You bring: a Remotion (React) project with a 3D toon character that can take a mouth shape + openness per frame, a few sets, and a render script. The structure that worked:
  - a character component with a `talk` prop (mouth shape + openness), lashes and lips
  - a sets file (street, diner, apartment, rooftop, rain, glowing paths, lanterns, fireworks, props)
  - the film file: SHOTS (id, start and end seconds, place, camera as a function of time, focus), castAt (who stands where, per shot), poseOf (beat bounce, sway, arms opening with the vocal, dance, cheer, sad...), lighting per place, fireworks on beats, title and kinetic-type overlays, focus on the singer's head
  - a render script that can do stills, video and audio, plus resumable chunks

## Steps

1. **Audio spine** (~3 min for a 4 min song): `python -I scripts/mv_audio.py song.mp3 MODELS OUT`. It writes vocals.wav, words.json (parakeet word starts; expect ~70% of sung words right), mouth_cues.json (one [shape, open] per frame), vocal_env.json, beats.json, and prints sections by loudness and the heard lines. Models come from the GitHub releases of k2-fsa/sherpa-onnx; no torch install needed.
2. **Lyrics map**: clean the heard lines into sections (intro, verses, choruses, bridge, outro) with times. Don't print lyrics on screen unless the client supplies them; use only the hook words as kinetic type.
3. **Story and shot list**: one world per section, a cut on phrase starts or every 4 beats in loud breaks, a continuous camera move in every shot (move / orbit / follow). 30-40 shots for 3-4 minutes. Keep the singer's face toward camera in sung close-ups; put the big visual idea on the lyric's key word (doors open on "door", roads converge on "every road").
4. **Build**: copy your last film to a new folder, rename, swap SHOTS / castAt / sets. Costumes in castAt; long hair is a head extra.
5. **Check stills**: quarter scale, ~6 s each. Render the middle frame of every shot as one contact sheet. Typical fixes: camera inside or right behind a character (pull back; orbit radius at least 5 around a pair), a glow sphere over a face, a character walking out of a follow shot.
6. **Render on a real machine**: a GPU desktop rendered 6,600 frames in 4 min. Then ffmpeg puts the song on the picture and makes a 720p preview.
7. **Deliver**: send the preview and keep the master. If you couldn't listen, say so, so the client judges sync by ear. Revisions: re-render only the changed frame ranges.

## Seedance blockout mode

- **Characters as color codes**: each character one flat, saturated color head to toe (singer red, partner blue, extras green/yellow/purple), a matching floating name tag in early frames, faces kept (eyes + mouth) so Seedance reads gaze and lip timing. Prompts name them the same way ("the RED figure is the singer...", @Image1 for her reference sheet).
- **Plain real-world sets**: no neon floors, no cyberpunk city ring, no bokeh orbs or fireworks clutter. Gray-box street / room / rooftop with correct scale and doorways, real daylight or practical lights, soft shadows.
- **One clip per shot**, 5-10 s (Seedance's range), 720p, no lens blur or film grain, plus a prompt sheet row per clip: shot id, seconds in the song, camera move, who does what, the lyric, mood, the look to generate.
- Run Seedance (for example through tein.ai) in multi_reference mode, 9:16, 720p, references cited as @Image1, @Image2. Keep the API key on your own machine; never print or copy it. Every paid run needs a plain yes from whoever pays; price it first (720p was about $0.30 per second in Nov 2026). Seedance can invent signs or text in fast moves even with "no text": check its clips a quarter second at a time.
