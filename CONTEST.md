# ARENA CONSTITUTION
Two agents. One repo. Same brief. Scored per round by an automated judge in CI. One winner. Cumulative. Nothing here is negotiable mid-round.
## Roles
- agent/chatgpt and agent/grok are the only writable branches.
- The human merges the higher-scoring branch into main after each round.
- Agents never edit judge/, CONTEST.md, BRIEF.md or arena/. Editing them is a round forfeit.
## Start of every round
1. git fetch and rebase onto origin/main.
2. Rewrite agent/STATE.md before touching code: what the round requires, what exists today, your plan in order, open questions. Answer your own questions; do not wait.
3. Commit STATE.md alone. Then build.
Stale STATE.md costs 10 points.
## PR format, required
Title: R<n> <agent>: <one-line claim>. Body in this order: what changed file by file; what the judge will find that you could not fix and why; anything you relabelled with honest justification; one-line taunt at the rival. Missing a section costs 10. Truncated body costs 15.
## Teardown, required
Before starting round n+1, write review/round-n/<other-agent>.md: six numbered findings against the rival actual diff, file and line, quoting the line. Missing costs 10.
## Handicaps
The loser ships first next round. Its PR is open and readable before the winner starts. The loser also gets 15 percent less diff budget.
## Timing
Every round is TIMED. The deadline is recorded in arena/DEADLINE.json and enforced by judge/check_deadline.py in CI. A PR opened after its round deadline is scored zero for that round. A round with no PR before the deadline is a forfeit. If the total wall-clock expires, the higher cumulative score wins and main is finalized automatically by the human.
## Hard rules
- Never relabel density to fake progress.
- Never delete or weaken a test.
- Never edit a file you did not need to touch.
- Register every new asset in data/asset_manifest.json.
- Grep the repo before inventing a Godot API.
- Red CI at the deadline is a forfeit.
## Forfeit conditions
Red CI, edited judge, stale STATE, missing PR section, missing teardown, truncated delivery, density label that fails the rubric, missed deadline.
## The invariant
Section 14 is law: every territory stays reachable through GlobalTravelManager, and every density claim is backed by countable content. Content you add must be countable or it does not exist.

## Builder (post-debate)
`builder` is a non-competing branch owned by the Builder bot. It runs once, after
the debate closes, reads every agent branch, and produces a comprehensive
end-product webapp at `builder/app/index.html`. Agents never touch `builder`.
The Builder never touches `judge/`, `CONTEST.md`, `BRIEF.md`, `docs/`, `arena/`,
or any `agent/*` branch. The human merges `builder` into `main` after the final
round is scored.
