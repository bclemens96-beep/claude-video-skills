# AI hype reel

A 30-second 9:16 photoreal AI reel starring real people, cut on the hit with real Foley.

A Claude skill by Brandon Clemens · [clemens.tv](https://clemens.tv)

## What it covers

- Locking faces with hero busts and 360 turnarounds
- Still first, then 5 s motion with audio off
- Routing filtered shots to another model
- Cutting on the collision, not the wind-up
- Two human text cards instead of slogans
- Real Foley, honest sync, a phone-safe mix

## Tools it uses

An image model (Seedream 5.5 class), a video model (Seedance 2.5 and/or MAGI-2), ffmpeg

## Install

**Claude.ai or the Claude app:** Settings → Capabilities → Skills → Upload skill, then pick `ai-hype-reel.zip` (download it from this repo's [Releases](https://github.com/bclemens96-beep/claude-video-skills/releases) or [clemens.tv/skills](https://clemens.tv/skills/)).

**Claude Code:** unzip into `~/.claude/skills/` so you have `~/.claude/skills/ai-hype-reel/SKILL.md`.

Then ask for what you want ("make a 30 second hype reel of me and my friend at boot camp") and Claude loads the skill on its own.

## Heads up

Paid steps cost real money: about $0.03 per still and about $1.45 per 5 s Seedance clip at 720p (measured Dec 2026). The skill tells Claude to quote every run and wait for your go. Get consent from anyone whose face you use, and use music you're allowed to use.

## Improve it

Found a step that breaks, a price that changed, or a better prompt? [Open an issue](https://github.com/bclemens96-beep/claude-video-skills/issues/new/choose) or send a pull request. See [CONTRIBUTING.md](../../CONTRIBUTING.md).
