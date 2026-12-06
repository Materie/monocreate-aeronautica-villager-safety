"""Local MIT, AI-assisted 2026-11-28. Explicit stage-only build; no game startup."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
NAME = "monocreate-aeronautica-villager-safety-0.1.0"
MAIN = "src/main/java/local/monocreate/villagersafety/VillagerSafety.java"
RESOURCE = "src/main/resources/META-INF/neoforge.mods.toml"
DOUBLE_NAMES = [
    "net/minecraft/world/entity/LivingEntity.java",
    "net/minecraft/world/entity/npc/Villager.java",
    "net/minecraft/server/level/ServerLevel.java",
    "net/minecraft/server/level/ServerPlayer.java",
    "net/neoforged/bus/api/EventPriority.java",
    "net/neoforged/fml/common/Mod.java",
    "net/neoforged/neoforge/common/NeoForge.java",
    "net/neoforged/neoforge/event/entity/living/LivingIncomingDamageEvent.java",
]
TESTS = ["tests/VillagerSafetyTest.java", *["tests/doubles/" + n for n in DOUBLE_NAMES]]
SOURCE_FILES = [
    MAIN, RESOURCE, *TESTS, "build.py", "BUILD-DEPENDENCIES.json", "LICENSE",
    "PROVENANCE.md", "README.md", "PACKAGING-PROVENANCE.json",
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encoded(value):
    return (json.dumps(value, indent=2) + "\n").encode()


def run(tool, args, work, label):
    argfile = work / (label + ".args")
    argfile.write_text("\n".join('"' + str(a).replace("\\", "/") + '"' for a in args),
                       encoding="utf-8")
    result = subprocess.run([tool, "@" + str(argfile)], capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(label + "\n" + result.stdout + result.stderr)
    return result.stdout + result.stderr


def archive(path, payload):
    with zipfile.ZipFile(path, "x") as z:
        for name, data in sorted(payload.items()):
            entry = zipfile.ZipInfo(name, (2026, 11, 28, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def bytecode(cp, cls):
    return subprocess.run(["javap", "-p", "-c", "-classpath", cp, cls],
                          capture_output=True, text=True, check=True).stdout


def method(text, signature):
    start = text.index("  " + signature)
    # Instructions have >=4 spaces; method declarations have exactly two.
    following = re.search(r"\n  \S", text[start + 3:])
    return text[start:] if following is None else text[start:start + 3 + following.start()]


def check_hooks(cp):
    living = method(bytecode(cp, "net.minecraft.world.entity.LivingEntity"),
                    "public boolean hurt(")
    edge = living.index("CommonHooks.onEntityIncomingDamage:")
    after = living[edge:].splitlines()[1:4]
    if not (len(after) == 3 and "ifeq" in after[0]
            and "iconst_0" in after[1] and "ireturn" in after[2]):
        raise ValueError("Incoming-damage cancellation no longer immediately returns false")
    hook = method(bytecode(cp, "net.neoforged.neoforge.common.CommonHooks"),
                  "public static boolean onEntityIncomingDamage(")
    if not all(marker in hook for marker in (
            "LivingIncomingDamageEvent", "NeoForge.EVENT_BUS", "post:", "isCanceled:")):
        raise ValueError("Expected cancellable incoming-damage event dispatch missing")
    event = bytecode(cp, "net.neoforged.neoforge.event.entity.living.LivingIncomingDamageEvent")
    if "implements net.neoforged.bus.api.ICancellableEvent" not in event:
        raise ValueError("Event is not cancellable")
    return "PASS pinned damage-event dispatch and early cancellation edges (static only)"


def build(libraries, output):
    # Refuse to overwrite old releases; callers supply a fresh output directory.
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        raise ValueError("Output directory must be empty; existing artifacts are preserved")
    source = {n: (ROOT / n).read_bytes() for n in SOURCE_FILES}
    lock = json.loads(source["BUILD-DEPENDENCIES.json"])
    paths = []
    for row in lock["classpath"]:
        path = libraries / row["path"]
        if sha(path.read_bytes()) != row["sha256"]:
            raise ValueError("Dependency pin mismatch: " + row["path"])
        paths.append(path)
    cp = os.pathsep.join(map(str, paths))
    log = [check_hooks(cp)]
    with tempfile.TemporaryDirectory(prefix="compile-", dir=output) as tmp:
        work = Path(tmp)
        production = work / "production"
        production.mkdir()
        log.append(run("javac", ["--release", "21", "-proc:none", "-cp", cp,
                                "-d", production, ROOT / MAIN], work, "production"))
        fixtures = work / "fixtures"
        fixtures.mkdir()
        # Freshly compile the exact production handler against doubles as well:
        # no game/dependency classes are executed by the handler tests.
        log.append(run("javac", ["--release", "21", "-proc:none", "-d", fixtures,
                                ROOT / MAIN, *(ROOT / n for n in TESTS)], work, "fixtures"))
        log.append(run("java", ["-ea", "-cp", fixtures,
                               "local.monocreate.villagersafety.VillagerSafetyTest"],
                       work, "handler-tests"))
        class_name = "local/monocreate/villagersafety/VillagerSafety.class"
        generated = {p.relative_to(production).as_posix() for p in production.rglob("*.class")}
        if generated != {class_name}:
            raise ValueError("Unexpected production classes: " + repr(generated))
        payload = {
            class_name: (production / class_name).read_bytes(),
            "META-INF/neoforge.mods.toml": source[RESOURCE],
            "LICENSE": source["LICENSE"],
            "PROVENANCE.md": source["PROVENANCE.md"],
            "PACKAGING-PROVENANCE.json": source["PACKAGING-PROVENANCE.json"],
        }
    jar = output / (NAME + ".jar")
    src = output / (NAME + "-source.zip")
    archive(jar, payload)
    archive(src, source)
    # Inspect actual exports rather than assuming archive inputs were preserved.
    for path, expected in ((jar, payload), (src, source)):
        with zipfile.ZipFile(path) as z:
            if z.namelist() != sorted(expected) or any(z.read(n) != d for n, d in expected.items()):
                raise ValueError("Export mismatch: " + path.name)
    manifest = {
        "authorship": "Local, AI-assisted 2026-11-28; MIT; see PROVENANCE.md",
        "source": {n: sha(d) for n, d in sorted(source.items())},
        "jar": {n: sha(d) for n, d in sorted(payload.items())},
        "archives": {p.name: sha(p.read_bytes()) for p in (jar, src)},
        "installed": False, "published": False, "runtime_acceptance": "NOT TESTED",
    }
    (output / "EXACT-CONTENTS.json").write_bytes(encoded(manifest))
    (output / "ALLOWLIST.md").write_text(
        "# Inspected stage-only export allowlist\n\n"
        "Local MIT code; dependency references only. Not publication approval.\n\n"
        "## JAR entries\n\n" + "".join("- `" + n + "`\n" for n in sorted(payload))
        + "\n## Matching source ZIP entries\n\n"
        + "".join("- `" + n + "`\n" for n in sorted(source))
        + "\nNo dependency JARs, bytecode captures, world/config/player data, private audit "
        "docs, old builds or compiled test doubles included.\n", encoding="utf-8")
    (output / "OFFLINE-TESTS.txt").write_text(
        "\n".join(log) + "\nPASS real-API compilation and exact archive inspection\n"
        "Runtime acceptance: NOT TESTED\n", encoding="utf-8")
    print(json.dumps(manifest["archives"], indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--libraries", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build(args.libraries, args.output)
