#!/usr/bin/env python3
"""Render client manifests and marketplaces from inventory; never install."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def projections(root: Path = ROOT) -> dict[str, str]:
    catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    repository = "https://github.com/Muratovnik/gamedesign-skills"
    author = {"name": "Nikolai Muratov", "url": "https://github.com/Muratovnik"}
    display_name = "Game Design"
    logo = "./assets/game-design.png"
    prompts = [
        "Adapt a four-line acrostic for a phone that shows one line at a time. Keep the clue fair.",
        "Tune the timing of a dodge and give me two situations to try in a prototype.",
        "Design a branching scene where a promise changes which routes the player can take later.",
    ]
    identity = {
        "name": catalog["name"], "version": version,
        "description": (
            "Design game mechanics, puzzles, economies and branching stories around what players "
            "can see, choose and do. Turn those choices into playable rules."
        ),
        "author": author,
        "license": "MIT",
    }
    listing = {
        **identity, "homepage": repository, "repository": repository,
        "keywords": ["game-design", "gameplay", "puzzles", "narrative", "prototyping"],
    }
    portable = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        **listing,
        "extensions": {"com.openai": {"interface": {
            "displayName": display_name,
            "shortDescription": "Design playable game mechanics",
            "longDescription": (
                "Work through a game design problem with concrete rules, examples and edge cases. "
                "Tune a dodge, balance a resource loop or adapt a puzzle across languages and screens. "
                "Use the results to plan a prototype and decide what to observe in playtests. "
                "The skills cannot tell you how real players will respond without playtest evidence."
            ),
            "developerName": author["name"],
            "category": "Developer Tools",
            "websiteURL": repository,
            "supportURL": repository + "/issues",
            "privacyPolicyURL": repository + "/blob/main/docs/privacy.md",
            "termsOfServiceURL": repository + "/blob/main/LICENSE",
            "defaultPrompt": prompts,
            "composerIcon": logo,
            "logo": logo,
        }}},
    }
    antigravity = {
        "$schema": "https://antigravity.google/schemas/v1/plugin.json",
        **listing, "displayName": display_name, "logo": logo, "suggestedPrompts": prompts,
    }
    marketplace_name = f"{catalog['name']}-source"
    codex_marketplace = {
        "name": marketplace_name,
        "interface": {"displayName": "Game Design source"},
        "plugins": [{"name": catalog["name"], "source": {"source": "local", "path": "./"},
                     "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                     "category": "Productivity"}],
    }
    claude_marketplace = {
        "name": marketplace_name, "owner": author,
        "description": identity["description"], "metadata": {"version": version},
        "plugins": [{"name": catalog["name"], "source": "./"}],
    }
    # Both clients discover the conventional skills/ directory. Listing it again
    # in Claude's additive field would create an unnecessary second load path.
    return {
        "plugin.json": json.dumps(portable, indent=2) + "\n",
        ".antigravity-plugin/plugin.json": json.dumps(antigravity, indent=2) + "\n",
        ".claude-plugin/plugin.json": json.dumps({**identity, "icon": logo}, indent=2) + "\n",
        ".agents/plugins/marketplace.json": json.dumps(codex_marketplace, indent=2) + "\n",
        ".claude-plugin/marketplace.json": json.dumps(claude_marketplace, indent=2) + "\n",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    changed = []
    for relative, expected in projections().items():
        path = ROOT / relative
        if not path.exists() or path.read_bytes() != expected.encode("utf-8"):
            changed.append(relative)
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(expected, encoding="utf-8", newline="\n")
    print(json.dumps({"status": "stale" if args.check and changed else "current", "files": changed}))
    return int(args.check and bool(changed))


if __name__ == "__main__":
    raise SystemExit(main())
