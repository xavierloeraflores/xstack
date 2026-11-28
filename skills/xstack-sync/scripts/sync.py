"""Install the top-level skills from the xstack default branch."""

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile


REPOSITORY = "https://github.com/xavierloeraflores/xstack.git"


def nested_packages(directory, names):
    return [name for name in names if (Path(directory) / name / "SKILL.md").is_file()]


def install(source, destination):
    target = destination / source.name
    if target.is_symlink() or (target.exists() and not target.is_dir()):
        raise ValueError(f"Expected a skill directory at {target}")

    with tempfile.TemporaryDirectory(dir=destination, prefix=".xstack-") as stage:
        new = Path(stage) / "new"
        previous = Path(stage) / "previous"
        shutil.copytree(source, new, symlinks=True, ignore=nested_packages)
        if target.exists():
            target.rename(previous)
        try:
            new.rename(target)
        except OSError:
            if previous.exists():
                previous.rename(target)
            raise
    print(f"Installed {source.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", required=True, type=Path, help="Selected skills directory")
    destination = parser.parse_args().dest.expanduser().resolve()
    with tempfile.TemporaryDirectory() as checkout:
        subprocess.run(["git", "clone", "--depth=1", REPOSITORY, checkout], check=True)
        revision = subprocess.check_output(
            ["git", "-C", checkout, "rev-parse", "HEAD"], text=True
        ).strip()
        print(f"xstack {revision} -> {destination}")
        destination.mkdir(parents=True, exist_ok=True)
        for source in sorted((Path(checkout) / "skills").iterdir()):
            if source.name.startswith(".") or source.is_symlink():
                continue
            if (source / "SKILL.md").is_file():
                install(source, destination)


if __name__ == "__main__":
    main()
