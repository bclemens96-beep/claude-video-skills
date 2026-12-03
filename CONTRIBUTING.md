# Contributing

Thanks for helping. You don't need to be a programmer: most skills are plain Markdown.

## Quick start

1. Fork the repo and create a branch.
2. Make your change.
3. Run the checker (Python 3.9+, no installs):
   ```sh
   python scripts/validate_skills.py
   ```
4. Open a pull request and fill in the template.

New here? Look for issues labeled [`good first issue`](https://github.com/bclemens96-beep/claude-video-skills/labels/good%20first%20issue). Comment "I'll take this" so nobody doubles up.

## What makes a good change

- **Measured, not guessed.** If you add a cost, a render time or a "this camera move works", say what you ran and when (for example "measured Dec 2026, 720p, 10 s").
- **One idea per pull request.** Small PRs get merged fast.
- **Keep the safety rules.** Don't remove consent checks, price quotes or "wait for a yes" steps.

## Adding a new skill

1. Copy `templates/your-skill-name` to `skills/<your-skill-name>` (lowercase, hyphens).
2. In `SKILL.md`, set `name:` to the folder name and write a `description:` that says when Claude should use it (under 1024 characters).
3. Fill in `README.md` for humans: what it makes, tools, install, costs.
4. Add a row to the table in the main `README.md`.
5. Run `python scripts/validate_skills.py`.

Your skill keeps your name: add `A Claude skill by <you>` to its README.

## Never commit

- API keys, tokens or `.env` files
- Paths from your own computer (your user folder, home directory or desktop)
- Real names, faces or voices of people who didn't agree to be public
- Generated videos or large binaries (link to them instead)

The checker blocks the obvious cases, but it can't catch everything. Please look.

## Code of conduct

Be kind and specific. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
