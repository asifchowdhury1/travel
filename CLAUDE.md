@AGENTS.md

## Claude Code only
- The shared rules are in `AGENTS.md`, imported above. Keep this file for things that apply only to Claude Code.
- **Cloud session** (`CLAUDE_CODE_REMOTE=true`): everything needed for site work is in the repo. The external drive and Asif's Mac are not reachable. If a task needs original photos or footage, do the rest and say that part needs a local session.
- **Local session**: run `git fetch` and check `git status` first, because cloud work lands on GitHub and the Mac copy falls behind. Private paths are in `CLAUDE.local.md`, which is never committed.
- Original photos and videos are read-only. Never move, rename or delete them unless Asif asks for that exact file.
- When Asif states a lasting preference, add it to `AGENTS.md` if it is a rule, or to `docs/PROJECT_CONTEXT.md` if it is history.
