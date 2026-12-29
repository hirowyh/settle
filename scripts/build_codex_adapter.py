#!/usr/bin/env python3
"""Build the Codex package and its marketplace entry from the settle skill."""

import json
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_PATH = Path("dist/codex/settle")
MARKETPLACE_NAME = "hirowyh-settle"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


def main():
    source_catalog = ROOT / ".claude-plugin/marketplace.json"
    source = json.loads(source_catalog.read_text(encoding="utf-8"))["plugins"][0]
    author = source["author"]
    category = "Developer Tools"
    manifest = {
        "name": source["name"],
        "version": "0.1.0",
        "description": source["description"],
        "author": author,
        "homepage": source["homepage"],
        "repository": source["repository"],
        "license": source["license"],
        "keywords": source["keywords"],
        "skills": "./skills/",
        "interface": {
            "displayName": "Settle",
            "shortDescription": "Build UI with natural motion",
            "longDescription": (
                "Describe a control, chart, widget, or short demo. Settle builds it "
                "in your project or as a standalone HTML file."
            ),
            "developerName": author["name"],
            "category": category,
            "capabilities": ["Instructions"],
            "websiteURL": source["homepage"],
            "defaultPrompt": ["Make a switch that feels really nice to click."],
        },
    }

    package = ROOT / PACKAGE_PATH
    if package.exists():
        if package.resolve() != package:
            raise ValueError(f"Expected the generated package directory at {package}")
        shutil.rmtree(package)
    shutil.copytree(
        ROOT / "skills/settle",
        package / "skills/settle",
        ignore=shutil.ignore_patterns(".DS_Store"),
    )
    shutil.copyfile(ROOT / "LICENSE", package / "LICENSE")
    write_json(package / ".codex-plugin/plugin.json", manifest)

    entry = {key: manifest[key] for key in ("name", "description", "version", "license")}
    entry.update({
        "source": {"source": "local", "path": f"./{PACKAGE_PATH.as_posix()}"},
        "category": category.lower(),
        "policy": {"installation": "AVAILABLE"},
    })
    write_json(ROOT / ".agents/plugins/marketplace.json", {
        "name": MARKETPLACE_NAME,
        "interface": {
            "displayName": f"Settle by {author['name']}",
            "shortDescription": manifest["interface"]["shortDescription"],
        },
        "plugins": [entry],
    })


if __name__ == "__main__":
    main()
