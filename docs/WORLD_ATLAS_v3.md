# GLOBAL WORLD ATLAS - v3.0 Milestone 3 Addendum
## 1. Purpose
Close out Milestone 3 by finishing the remaining settlement-level territories to authored density, wiring the complete global travel graph, and shipping the atlas codex browser. All content must be countable, placed and reachable.
## 2. Density labels
Two labels only. A territory may claim authored_full_m1 only if it meets the full bar. A territory with the settlement_m3 label is a regional hub: real and playable, explicitly not full density, and the UI must say so.
- authored_full_m1: 24+ buildings, 8+ interiors, 30+ named NPCs, ambient audio, full atlas entries.
- settlement_m3: 6+ buildings, 1+ interior, 2+ named NPCs, ambient audio, entries marked as regional hub.
Relabelling upward without the content behind it is a failure, not progress.
## 3. Territory matrix
Seven territories. Exactly one may be authored_full_m1.
| Territory | Label | Buildings | Interiors | Named NPCs |
|---|---|---|---|---|
| terraced_kingdoms | authored_full_m1 | 24 | 8 | 30 |
| maritime_republics | settlement_m3 | 6 | 1 | 2 |
| imperial_cities | settlement_m3 | 6 | 1 | 2 |
| great_exchange | settlement_m3 | 6 | 1 | 2 |
| sacred_territories | settlement_m3 | 6 | 1 | 2 |
| ancestral_republics | settlement_m3 | 6 | 1 | 2 |
| sealed_territories | settlement_m3 | 6 | 1 | 2 |
## 4. Atlas codex
res://data/atlas_entries.json carries 35 entries across six categories: era (7), architectural_family (8), territory (7), primer (1), landmark (6), trade_route (6). Every entry carries an evidence_label and a citation. The codex pane is keyboard-navigable, filterable by category, searchable by territory, and surfaces the evidence label on every entry.
## 5. Ambient audio
Each territory owns res://audio/ambient_<territory>.ogg. No territory ships without it. Missing audio is a blocked state, not a polish item.
## 6. Civilisation simulation
CivilisationSim owns economic, cultural and structural state only. It does not own travel or placement. Shock propagation runs along connectivity edges and is deterministic per seed.
## 7. GlobalTravelManager
GlobalTravelManager is the only travel authority. Travel preserves and restores per-territory serialised state; exiting a territory writes its state back to disk.
## 8. Asset manifest
Every new asset is registered in res://data/asset_manifest.json with path, type and source. Unregistered assets are orphans.
## 9. Naming
Territory ids are snake_case and frozen. Scene, NPC and audio files derive from the territory id. No new ids without a matrix row.
## 10. Performance
60fps at 1080p on integrated graphics. Hubs budget 200 draw calls. The codex pane must not stall the main thread.
## 11. Save integrity
Per-territory state is versioned. A save from a previous schema loads or migrates; it never silently drops fields.
## 12. Accessibility
Full keyboard traversal of the codex and every menu. Reduced-motion mode. UI text scales to 150% without clipping.
## 13. Definition of done
Every territory meets its label bar, every territory is reachable, every entry is labelled and cited, the codex is complete, and CI is green.
## 14. Scope rule
A round may touch at most one territory density plus shared systems. If a change makes any territory unreachable, the round fails regardless of everything else.
