# AI movie scene recipe

Put real people in a short movie parody, from beat plan to final edit.

A Claude skill by Brandon Clemens · [clemens.tv](https://clemens.tv)

## What it covers

- Story shape that holds for 60 s
- Cut sheets from real photos
- Camera moves Seedance follows (and ones it fails)
- Props, paper and dialogue rules
- Render checks and spend limits

## Tools it uses

Seedance 2.5, Seedream, Tein, faster-whisper

## Works well with

- Pill blockout editor (`tein-blockout-editor`)
- Camera reference shots (`camera-reference-shots`)

## Install

**Claude.ai or the Claude app:** Settings → Capabilities → Skills → Upload skill, then pick `ai-movie-scene-recipe.zip` (download it from this repo's [Releases](https://github.com/bclemens96-beep/claude-video-skills/releases) or [clemens.tv/skills](https://clemens.tv/skills/)).

**Claude Code:** unzip into `~/.claude/skills/` so you have `~/.claude/skills/ai-movie-scene-recipe/SKILL.md`.

Then just ask for what you want ("make a 45-second movie parody starring my friend") and Claude loads the skill on its own.

## Heads up

Paid steps (Seedance, Seedream, ElevenLabs) cost real money. The skill tells Claude to quote every run and wait for your go. Prices were measured in Nov 2026; check current pricing. Get consent from anyone whose face or voice you use.

## Improve it

Found a step that breaks, a price that changed, or a better prompt? [Open an issue](https://github.com/bclemens96-beep/claude-video-skills/issues/new/choose) or send a pull request. See [CONTRIBUTING.md](../../CONTRIBUTING.md).
