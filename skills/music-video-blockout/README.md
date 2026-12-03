# Music video from one song

A lip-synced 3D cartoon video from one audio file, with no paid services.

A Claude skill by Brandon Clemens · [clemens.tv](https://clemens.tv)

## What it covers

- Audio spine script (included)
- Lyrics map and shot list
- Contact-sheet checks
- Seedance blockout mode

## Tools it uses

Remotion, sherpa-onnx, librosa, Seedance (optional)

## Works well with

- Camera reference shots (`camera-reference-shots`)

## Install

**Claude.ai or the Claude app:** Settings → Capabilities → Skills → Upload skill, then pick `music-video-blockout.zip` (download it from this repo's [Releases](https://github.com/bclemens96-beep/claude-video-skills/releases) or [clemens.tv/skills](https://clemens.tv/skills/)).

**Claude Code:** unzip into `~/.claude/skills/` so you have `~/.claude/skills/music-video-blockout/SKILL.md`.

Then just ask for what you want ("make a cartoon music video for this song") and Claude loads the skill on its own.

## Heads up

Paid steps (Seedance, Seedream, ElevenLabs) cost real money. The skill tells Claude to quote every run and wait for your go. Prices were measured in Nov 2026; check current pricing. Get consent from anyone whose face or voice you use.

## Improve it

Found a step that breaks, a price that changed, or a better prompt? [Open an issue](https://github.com/bclemens96-beep/claude-video-skills/issues/new/choose) or send a pull request. See [CONTRIBUTING.md](../../CONTRIBUTING.md).
