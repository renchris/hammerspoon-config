---
description: Exhaustive multi-lens improvement and security pass over hammerspoon-config (by-hand plan reconcile, static checks, first-principles security review, Cloudflare security-audit, Codex Security, GPT-6-Astra), adversarially verified into one ranked backlog. Thin adapter over the canonical command in reso-management-app.
argument-hint: "[all|gather-only|consolidate|<lens-name>] [--implement-safe|--plan-only]"
allowed-tools: ["Bash", "Glob", "Grep", "Read", "Edit", "Task", "Skill", "Workflow"]
---

# /exhaust-improvements — hammerspoon-config adapter

**The method is not here.** Read it from trunk, including its § "Running in a sibling reso repo":

```bash
git -C ~/Development/reso-management-app fetch -q origin main
git -C ~/Development/reso-management-app show origin/main:.claude/commands/exhaust-improvements.md
```

## What differs here

- **Stack:** a Hammerspoon (Lua) configuration for macOS: `init.lua` loads modules under `hsc/`
  (screenshot-to-clipboard pipeline, break-glass rescue chooser, smart paste, Dock app
  shortcuts, lockwatch menubar); Bash install, uninstall and launchd supervision scripts; a
  Python and Swift benchmark under `bench/`. No web server, no React, no Next: lenses B, E, I
  and J do not apply. About 30 files, so lens F (grok-wiki) is not run.
- **Dedup ledger:** `docs/plans/IMPROVEMENT_LEDGER.md` (created by the first pass, 2026-12-10).
  Also dedup against `docs/plans/SCREENSHOT_PIPELINE_100P.md` and `docs/TROUBLESHOOTING.md`.
- **Lens C (gates):** the repo has no CI and no gate script. The static checks are
  `shellcheck scripts/*.sh`, `plutil -lint launchd/*.plist`, `python3 -m py_compile bench/*.py`,
  and a Lua syntax check (`luac -p`) where a Lua toolchain is installed. None of them runs the
  configuration.
- **Security surface:** the lockwatch Pushover credential file it reads and the page it posts;
  every `hs.task` argument built from a file name, clipboard content or a JSON state file; the
  break-glass rescue actions; the installer's launchd plist and its paths.

## DO-NOT-FIX landmines

- **Never land a change to a key binding, a hotkey, an event tap or a window behaviour.** This
  configuration drives the operator's own keyboard and windows. Queue such a change in a plan;
  never commit it during a sweep.
- **No lens may run `hs`, `scripts/install.sh`, `scripts/uninstall.sh`, `scripts/supervise.sh`
  or reload Hammerspoon,** and no lens may post to Pushover or read
  `~/.config/lr-page/pushover.env`. Review the code only.
- **No synchronous process call on the main thread.** `hs.execute`, `os.execute`, `io.popen`
  and `hs.osascript` are banned by design (`hsc/dock.lua:4-14`, plan Phase 3); a fix that adds
  one is wrong. `hs.task` is the sanctioned path.
- **The kqueue/dispatch-vnode helper is closed** (plan Phase 7 item 3); do not propose it again.

## Landing

No `CLAUDE.md`, no CI, no deploy. Land documents only by fast-forwarding `main`. Any code change,
however mechanical, is parked on a branch with a plan, because nothing in the repo can check it.
