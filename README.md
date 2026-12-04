# Claude video skills

**Open-source Claude skills for making real videos with AI:** movie scenes starring real people, family memory films, lip-synced music videos and animated Shorts. Each skill is a playbook Claude follows step by step, with the camera rules, checks and spend limits that came from actually shipping these videos.

[![Validate skills](https://github.com/bclemens96-beep/claude-video-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/bclemens96-beep/claude-video-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-c2182f.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-ffd23f.svg)](CONTRIBUTING.md)

⭐ **Star the repo** if a skill saved you a render. It's how other creators find it.

## The skills

<!-- skills-table:start -->
| Skill | What it does | Tools |
|---|---|---|
| [ai-movie-scene-recipe](skills/ai-movie-scene-recipe) | Real people in a short movie parody, beat plan to final edit | Seedance 2.5, Seedream, Tein |
| [tein-blockout-editor](skills/tein-blockout-editor) | Plan an exact camera in 3D with stand-in pills before you spend | 3D Blockout Editor, Seedance 2.5 |
| [camera-reference-shots](skills/camera-reference-shots) | Blender camera references Seedance copies exactly | Blender, ffmpeg |
| [photo-memory-film](skills/photo-memory-film) | A family's real photos into a 60-second film | Seedream, Seedance, ElevenLabs |
| [music-video-blockout](skills/music-video-blockout) | Lip-synced cartoon music video from one song, no paid services | Remotion, sherpa-onnx, librosa |
| [pin-cutsheet-animation](skills/pin-cutsheet-animation) | 2D world / 3D camera Shorts pinned to the second | any image + video model |
| [ai-hype-reel](skills/ai-hype-reel) | 30-second photoreal AI hype reel of real people, cut on the hit | Seedream, Seedance 2.5, MAGI-2, ffmpeg |
<!-- skills-table:end -->

Browse them with previews at **[clemens.tv/skills](https://clemens.tv/skills/)**.

## Install a skill

- **Claude.ai or the Claude app:** download the skill's zip from [Releases](https://github.com/bclemens96-beep/claude-video-skills/releases), then Settings → Capabilities → Skills → Upload.
- **Claude Code:** copy the folder into `~/.claude/skills/`:
  ```sh
  git clone https://github.com/bclemens96-beep/claude-video-skills
  cp -r claude-video-skills/skills/photo-memory-film ~/.claude/skills/
  ```

Then ask for the video ("turn these five photos into a memory film"). Claude loads the skill on its own.

## Contribute

This repo gets better every time someone ships a video with it. Good ways to help, from smallest to biggest:

1. **Report what broke.** A model changed, a price moved, a camera move stopped working: [open an issue](https://github.com/bclemens96-beep/claude-video-skills/issues/new/choose).
2. **Pick a [good first issue](https://github.com/bclemens96-beep/claude-video-skills/labels/good%20first%20issue).** Most are a few lines of Markdown or Python.
3. **Improve a skill.** Add a check, a measured cost, a prompt that works better.
4. **Add your own skill.** Copy [`templates/your-skill-name`](templates/your-skill-name), fill it in, open a pull request.

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. It takes two minutes.

## Rules every skill follows

- **Consent first.** Only use the face or voice of someone who agreed.
- **Quote before you spend.** Paid steps show a price and wait for a yes.
- **Stills before video, drafts before finals.**
- **No secrets.** Skills never contain API keys, personal paths or private names. CI checks this.

## Who's behind it

Started by [Brandon Clemens](https://clemens.tv), who makes AI videos and posts the how-to on [Instagram](https://www.instagram.com/bclemens27/) and [clemens.tv](https://clemens.tv). Every contributor is listed on the [contributors page](https://github.com/bclemens96-beep/claude-video-skills/graphs/contributors).

Skills are community-made and not affiliated with or endorsed by Anthropic. MIT licensed.
