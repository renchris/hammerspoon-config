---
status: open
---

# Exhaust-improvements report — 2026-12-10 @ `aa3920b`

First pass (trunk `8f795b7` plus the adapter commit), through `.claude/commands/exhaust-improvements.md`.
Build readiness: n/a — the operator's own configuration.

**Open security findings: 3, held privately** (this repository is public and they are not fixed).
Two are in the on-demand bench, one in the live screenshot pipeline; all are low severity and each
waits on a runtime fact.

## Phase 0 (Agent Team Orchestration) for the queue below

- **Execution locus:** L, one small session after the operator reviews it. Every queued item is in
  `hsc/lockwatch.lua`, `hsc/screenshot/init.lua` or `bench/`; none changes a key binding or window
  behaviour, but nothing in the repo can test them, so each lands only after an operator-run check.
- **Lead context budget:** this report is the whole brief.

## Pass kind per lens

| Lens | Prior pass | Decision |
|---|---|---|
| A by-hand reconcile | none | full: `SCREENSHOT_PIPELINE_100P.md` against HEAD, plus the 13 files changed since its last commit |
| B, E, I, J | n/a | not applicable: Lua configuration, no React or Next |
| C static checks | none | `plutil -lint` ok, `py_compile` ok, `swiftc -parse` ok; `shellcheck`: 4 notes, none actionable (two functions called from a `trap`, a literal `~` in a display string, one info). No Lua toolchain installed, so `luac -p` did not run |
| D first-principles security | none | full |
| F grok-wiki | n/a | not run: about 30 files |
| G Cloudflare security-audit | none | full (P1): 20 units (15 covered, 5 candidate) |
| H Codex Security | none | full (P1): sealed `aa3920bf_20261210T1414Z`, **partial**, 5 deferrals, 0 reportable after its policy pass |
| K GPT-6-Astra | none | full, 1 shard: ran clean of the safeguard; its one lead converged with Claude lenses |

Model note: hunt and review slots ran on Opus at xhigh instead of Fable (sweep quota rule).

## Landed

| Commit | What |
|---|---|
| `aa3920b` | adapter, and `.gitignore` tracks only `.claude/commands/` |
| this commit | three dated corrections appended to `SCREENSHOT_PIPELINE_100P.md` (no sound and two timers; W1 receipts' on-`main` hashes; the single-instance guard only logs), this report, and the ledger |

## Queue (needs an operator-run check; no key binding or window behaviour involved)

1. **The lockwatch dead-man page may never send** (lenses A + D). `page()` passes a table to
   `hs.http.encodeForQuery` (`hsc/lockwatch.lua:56`), which Hammerspoon 1.1.1 documents as
   string-only; `paged = true` is set first (`:98`), so a failure never retries, and the shared
   rate-limited log key hides the error. Runtime fact: whether the native call raises or returns nil
   for a table. Fix: build `k=encodeForQuery(v)` pairs by hand, set `paged` only after success,
   log failures under their own key.
2. **A tick right after wake can page falsely** (`hsc/lockwatch.lua:97`): the post-wake grace needs
   the wake notification to arrive before the next 15 s tick, and a dark wake posts none.
3. **A post-copy error re-copies the same shot every tick** (`hsc/screenshot/init.lua:246`):
   `finish()` marks the shot copied but removes it from `pending` only on its last line.
4. The three privately held security items, bench first.

Plan status: `SCREENSHOT_PIPELINE_100P.md` Phases 1-6 landed (checked by content); Phase 7, critic
items 6/8/10, open questions 2/3/5/6/7 and both real-use acceptance rows are open.

## What was NOT covered

- Nothing was executed: no `hs`, no reload, no install or supervise script, no bench, no Pushover
  call (adapter landmines; no OS sandbox). Runtime logs were not read.
- Out-of-repo programs it launches (`~/.claude/scripts/break-glass/rescue.sh`, lockprobe) were not
  reviewed.
- `bench/` and `scripts/` files unchanged since the plan's last commit were grepped, not read line
  by line, by lens A (lenses D, G and H read them).
