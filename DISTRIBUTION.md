# monocreate-aeronautica-villager-safety — distribution notes

Original Materie release documentation with AI assistance, 2026-12-02.

These distribution notes alone are MIT; see LICENSE-DISTRIBUTION.txt.

Not an official Minecraft product; not approved by or associated with Mojang or Microsoft.
This project does not imply endorsement by its installed dependencies.

## Downloads and source

Keep the following artifacts and matching source archives together in the same release.
The repository contains readable preferred source; each component README describes its build.
SHA256SUMS records the exact release assets. Dependency JARs are not included.

- `monocreate-aeronautica-villager-safety-0.1.0-source.zip`
- `monocreate-aeronautica-villager-safety-0.1.0.jar`

Preserve all scoped licenses, notices and provenance. No repository-wide MIT
notice supersedes a component or upstream file's terms.

## Reproducing the selected artifact

The retained matching-source build used Temurin 21.0.13+9, targeting Java 21
with --release 21. Use that compiler version for byte comparisons; other
compilers may produce different synthetic/lambda classes. This is a build
toolchain statement, not a requirement to run Minecraft on that JDK.

## Compatibility

Use the exact Minecraft/NeoForge/dependency versions described by the component
source. Packaging/build evidence does not certify every gameplay path or an
existing world's safe migration. Do not combine older same-ID helper JARs
with their replacements.


## Loader declaration repair — 0.1.1

Original Materie/AI-assisted metadata/documentation change, 2026-12-06, scoped MIT.
NeoForge requirement is now `[21.1.265,21.1.266]`, not an unbounded future-version claim.
Gameplay Java and functional resources are unchanged. The build remains pinned to
the retained NeoForge 265 compile inputs; broader declaration is NOT runtime proof.
Keep existing licenses/notices and distribute this exact matching preferred source.
Outputs: `monocreate-aeronautica-villager-safety-0.1.1.jar` and `monocreate-aeronautica-villager-safety-0.1.1-source.zip`.
Actual full-pack 266 startup/gameplay acceptance is still pending.
