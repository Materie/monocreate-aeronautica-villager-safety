# Provenance and dependency scope

All helper code, tests, packaging and documentation are independently authored
locally for Materie with AI assistance, 2026-11-28, under LICENSE (MIT).
No village-mod source/assets, upstream implementation, artwork or data is bundled.
Minecraft/NeoForge identifiers and API signatures are references to independently
provisioned dependencies, not a grant to redistribute those dependencies.

Compile: Minecraft 1.21.1, NeoForge 21.1.265, Java 21 target; exact external
classpath paths/hashes are in BUILD-DEPENDENCIES.json. Obtain the unmodified
dependencies through official Minecraft/NeoForge tooling (https://neoforged.net/).
No dependency JAR, extracted bytecode or game library is exported.

Read-only compatibility inspection:
AdChimneys-1.21.1-11.1.14.0-NeoForge-build.1236.jar
SHA256 f0696e673c3629956c5b2e8a773d0f4eb9bbce0e1718b4f233d750ac3a1ca1af.
Source project: https://www.curseforge.com/minecraft/mc-mods/advanced-chimneys
Selected SmokeInhalation methods were inspected for API calls only; no upstream
bodies are incorporated and no redistribution/adaptation permission is assumed.
The helper has no AdChimneys runtime or build dependency.
The observed suffocation route calls LivingEntity.hurt with wither damage;
smoke also applies poison and blindness. Damage cancellation does not clear effects
or refill air. This static finding is not combined-pack runtime acceptance.

NeoForge's cancellable LivingIncomingDamageEvent is the sole runtime integration.
API-shape test doubles are locally authored, source-only fixtures; they are neither
upstream implementations nor proof of actual game event dispatch.

Canonical packaging, locally authored with AI assistance, 2026-11-30:
display title, artifact/build names and release-specific documentation only;
plus fail-closed empty-output checks for the caps builder. Production Java,
test source, IDs, dependency pins and mechanics are unchanged. Exact input
archive identities are retained in PACKAGING-PROVENANCE.json. Historical
EXPORT-PROVENANCE.json, where present, describes the earlier input, not
the hashes of this renamed/rebuilt package. Local MIT remains scoped to
independently authored code; no dependency redistribution is authorized.
