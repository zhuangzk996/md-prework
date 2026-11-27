"""Build the in-browser Python lab for the MD prework site."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
NOTEBOOK = "md-prework.ipynb"


def build(destination: Path) -> None:
    source = ROOT / NOTEBOOK
    with source.open(encoding="utf-8") as handle:
        notebook = json.load(handle)
    if notebook.get("nbformat") != 4 or not notebook.get("cells"):
        raise ValueError(f"{source.name} must be a populated version 4 notebook")
    destination = destination.resolve()
    destination.mkdir(parents=True, exist_ok=True)
    lab = destination / "lite"
    if lab.exists() and (lab.is_symlink() or not (lab / "jupyter-lite.json").is_file()):
        raise ValueError(f"Refusing to replace an unrecognized directory: {lab}")

    # The build has its own empty project so it can only publish the intended notebook.
    with tempfile.TemporaryDirectory(prefix="md-lite-") as temporary:
        project = Path(temporary)
        contents = project / "contents"
        contents.mkdir()
        shutil.copyfile(source, contents / NOTEBOOK)
        candidate = project / "site"
        executable = shutil.which("jupyter-lite", path=str(Path(sys.executable).parent) + os.pathsep + os.environ.get("PATH", ""))
        if not executable:
            raise RuntimeError("Install requirements.txt in the active Python environment.")
        subprocess.run(
            [executable, "build", "--lite-dir", str(project), "--contents", str(contents),
             "--output-dir", str(candidate), "--apps", "lab", "--no-sourcemaps"],
            cwd=project, check=True,
        )
        for path in ("lab/index.html", "jupyter-lite.json", f"files/{NOTEBOOK}"):
            if not (candidate / path).is_file():
                raise RuntimeError(f"JupyterLite build is missing {path}")
        if json.loads((candidate / "files" / NOTEBOOK).read_text(encoding="utf-8")) != notebook:
            raise RuntimeError("The published notebook differs from the source.")

        with tempfile.TemporaryDirectory(prefix=".md-publish-", dir=destination) as checkpoint:
            ready = Path(checkpoint) / "new"
            backup = Path(checkpoint) / "previous"
            shutil.copytree(candidate, ready)
            if lab.is_dir():
                os.replace(lab, backup)
            try:
                os.replace(ready, lab)
            except OSError:
                if backup.is_dir():
                    os.replace(backup, lab)
                raise

    if destination != ROOT:
        for name in ("index.html", NOTEBOOK):
            shutil.copyfile(ROOT / name, destination / name)
    print(f"Site: {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=ROOT, help="Output directory for both entries")
    build(parser.parse_args().site)
