# MonoCreate Aeronautica Villager Safety 0.1.0 — staged candidate, not installed

All `Villager` instances (including babies, imported/trading-hall villagers and
subclasses) ignore incoming damage if no living, non-spectator player is within
128 blocks, inclusive, measured in 3D from entity positions in the same dimension.
Creative and adventure players count. Wandering traders, zombie villagers, guards
and unrelated NPCs are not included unless they actually subclass `Villager`.
The rule works in every dimension and on damage events, with no residency records,
saved flags, periodic entity scans, chunk loading or configuration files.

All damage sources reaching the event are canceled, not only combat/fire.
Protection changes immediately on the next damage event after player movement,
death, logout or dimension travel. No healing, resurrection, pacification or mob
removal. Damage/effects/hazards can resume immediately when a player returns.
Direct removal, direct health edits, transformations not using damage and damage
to buildings are not protected. Another mod overriding cancellation can interfere.

Cost: one pass over that dimension's connected player list per villager damage
event, early-exit on a qualifying player; no per-villager retained bookkeeping.
No claim of measured combined-pack performance or perfect mod compatibility.

## Rebuild (stage only)

Provision JDK21+, Python3.11+ and the exact unmodified external libraries in
BUILD-DEPENDENCIES.json using official supported tooling. Then:

```text
python -B build.py --libraries /path/to/PrismLauncher/libraries --output /path/to/new-stage
```

The builder hash-checks dependencies, compiles real production APIs, runs the
actual handler against locally authored API-shape doubles, checks the pinned
NeoForge damage hook, and exports only the explicit source/JAR allowlists.
It never downloads, installs, launches Minecraft or reads worlds/configs.
LICENSE and PROVENANCE.md accompany the JAR and matching source ZIP.

## Runtime acceptance still required

Under separately authorized disposable-world scope, verify dedicated/integrated
loading, natural and imported villagers, damage outside/inside/exactly at radius,
player arrival/departure/dimension changes, creative/spectator/dead players,
combat/projectiles/explosion/fire/lava/fall/drowning/suffocation/poison and actual
AdChimneys smoke. Verify unrelated entities are unaffected and existing village
spawn/window/raid rules remain unchanged. Do not infer smoke-free surroundings:
blindness/poison/air loss are not removed. No live deployment or publication approved.

## Canonical packaging

Build outputs `monocreate-aeronautica-villager-safety-0.1.1.jar` and `monocreate-aeronautica-villager-safety-0.1.1-source.zip`.
The canonical name changes display/packaging only, not mod IDs, Java packages,
Mixin identifiers, dependencies or gameplay. Retain the matching source,
LICENSE and provenance. This rebuilt candidate is not the exact earlier
runtime-tested artifact. Combined-pack acceptance and publication approval
remain separate. No download or live migration is performed by this build.


## Loader declaration repair — 0.1.1

Original Materie/AI-assisted metadata/documentation change, 2026-12-06, scoped MIT.
NeoForge requirement is now `[21.1.265,21.1.266]`, not an unbounded future-version claim.
Gameplay Java and functional resources are unchanged. The build remains pinned to
the retained NeoForge 265 compile inputs; broader declaration is NOT runtime proof.
Keep existing licenses/notices and distribute this exact matching preferred source.
Outputs: `monocreate-aeronautica-villager-safety-0.1.1.jar` and `monocreate-aeronautica-villager-safety-0.1.1-source.zip`.
Actual full-pack 266 startup/gameplay acceptance is still pending.
