"""Prepare a fresh Windows tools directory without modifying the Codex profile."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import shutil
import sys
from zipfile import ZipFile


def prepare(source, rtk, target):
    packages = json.loads(Path(__file__).with_name("packages.json").read_text())
    archives = {}
    for name, spec in packages.items():
        path = rtk if name == "rtk.zip" else source / name
        if name == "rtk-develop.zip" and not path.exists():
            continue  # Reference source only. Windows uses the release binary.
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != spec["sha256"]:
            raise ValueError(f"SHA-256 mismatch: {path}")
        archives[name] = data

    target.mkdir(parents=True, exist_ok=False)
    with ZipFile(io.BytesIO(archives["rtk.zip"])) as binary:
        binary.extract("rtk.exe", target / "bin")
    for name in ("skills-main", "i-have-adhd-main", "TokenEconomizer-main"):
        with ZipFile(io.BytesIO(archives[name + ".zip"])) as archive:
            for entry in archive.namelist():
                if entry.startswith((name + "/skills/", name + "/plugin/",
                                     name + "/tokeneconomizer/", name + "/.claude-plugin/",
                                     name + "/LICENSE")) and not entry.startswith(name + "/plugin/lib/"):
                    archive.extract(entry, target)

    for name, count in (("skills-main", 40), ("i-have-adhd-main", 1)):
        skills = list((target / name / "skills").rglob("SKILL.md"))
        if len(skills) != count:
            raise ValueError(f"Unexpected skill count in {name}")
        for skill in skills:
            shutil.copytree(skill.parent, target / "skills" / skill.parent.name)

    root = target / "TokenEconomizer-main"
    plugin = root / "plugin"
    shutil.copytree(root / "tokeneconomizer", plugin / "lib/tokeneconomizer")
    bootstrap = plugin / "scripts/te_bootstrap.py"
    python = Path(sys.base_prefix) / "python.exe"
    if not python.is_file() or not bootstrap.is_file():
        raise FileNotFoundError("Windows Python or te_bootstrap.py missing")
    hooks = plugin / "hooks/codex-hooks.json"
    config = json.loads(hooks.read_text(encoding="utf-8"))
    paths = [str(p).replace("'", "''") for p in (python, bootstrap)]
    command = f"& '{paths[0]}' -B -X utf8 '{paths[1]}' hook --host codex"
    for groups in config["hooks"].values():
        for group in groups:
            for hook in group["hooks"]:
                hook["commandWindows"] = command
    hooks.write_text(json.dumps(config, indent=2), encoding="utf-8")
    launcher = f'@echo off\n"{python}" -B -X utf8 "{bootstrap}" cli --host codex %*\n'
    (target / "bin/te.cmd").write_text(launcher, encoding="mbcs")
    print(f"Prepared 41 skills, TokenEconomizer and RTK in {target}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path.home() / "Downloads")
    parser.add_argument("--rtk", type=Path, help="Path to the Windows release ZIP")
    parser.add_argument("--target", type=Path, required=True)
    args = parser.parse_args()
    prepare(args.source, args.rtk or args.source / "rtk.zip", args.target.resolve())
