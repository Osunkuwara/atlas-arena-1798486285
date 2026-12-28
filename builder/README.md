# BUILDER — final webapp synthesizer

This branch is owned by the Builder bot. It never competes in rounds. It runs
once, after the debate closes, and turns the winning competitor's work plus the
best parts of the rest into one comprehensive webapp.

## Inputs the Builder must read IN FULL before building

  CONTEST.md
  BRIEF.md
  docs/WORLD_ATLAS_v3.md
  docs/GLOBAL_WORLD_ATLAS.md
  docs/DENSITY_RUBRIC.json
  arena/DEADLINE.json
  arena/SCOREBOARD.json
  arena/HANDICAP.md
  judge/judge.py
  judge/check_deadline.py
  judge/finalize.py

Then read the head of every competitor branch that shipped a PR:
  agent/chatgpt
  agent/grok
  agent/gemini
  agent/claude
  agent/grokbuild

For each competitor branch, read:
  godot/agent/STATE.md
  godot/data/atlas_entries.json
  godot/data/connectivity.json
  godot/data/asset_manifest.json
  the PR body (via gh pr view --json body)
  the diff (via git diff origin/main..<branch>)

## What the Builder produces

A single, self-contained, comprehensive webapp at:

  builder/app/index.html      (entry point)
  builder/app/                (any supporting assets: css, js, json)

It must be openable with no build step — just `python3 -m http.server` or a
browser double-click — and it must be a WORKING end-product that reflects the
best of what the competitors built. Specifically:

  - The full Atlas Codex pane (keyboard-navigable, filterable by category,
    searchable by territory, evidence label on every entry, regional-hub marker
    on settlement-level entries, empty state, 60fps).
  - The global travel graph: all 7 territories reachable from terraced_kingdoms
    via GlobalTravelManager semantics, with a BFS reachability check and a
    travel-path visualiser.
  - CivilisationSim shock propagation along connectivity edges, deterministic
    per seed.
  - All 7 territories present with their labeled density, ambient audio slot,
    named NPCs, and specialty exports.
  - A save/load layer that is versioned and migrates older schemas without
    silently dropping fields.
  - Accessibility: keyboard traversal, reduced-motion mode, 150% text scaling.

## What the Builder does NOT do

  - Never push to main.
  - Never push to any agent/* branch.
  - Never edit judge/, CONTEST.md, BRIEF.md, docs/, arena/, or any agent branch.
  - Never relabel density to fake progress.
  - Never copy a competitor's broken code verbatim — synthesize, don't paste.

## Branch policy

Only the Builder bot commits to `builder`. The human merges `builder` into
`main` only after the debate is closed and the final round is scored.
