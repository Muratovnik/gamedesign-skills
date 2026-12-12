# Contributing

This repository owns the seven Game Design methods and their examples. General
research, implementation, testing and audit methods belong to the separately
maintained [Assay project](https://github.com/Muratovnik/assay). Before changing
a method, read [AGENTS.md](AGENTS.md), choose its owning skill and inspect the
game or package revision that the change affects.

For a subject-method change, show the affected game relationship, the local
design basis, a concrete construction or revision, and a nearby legitimate
alternative. Preserve expressive play without victory, permanent assistance,
purposeful repetition and accepted endings where they fit the design. Do not
turn one example into a universal requirement.

## Prepare the development environment

Use Python 3.11 or newer from the repository root. Create the environment on
first use and install dependencies again when `requirements-dev.txt` changes.
In Bash:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
```

On Windows, create the environment with `py -3.11 -m venv .venv` and install
with `.venv\Scripts\python -m pip install -r requirements-dev.txt`.

## Run the maintainer checks

Run these checks in the prepared environment. They cover structure and the
named deterministic examples. Model comparisons and evidence of human
experience are separate activities. Use `.venv\Scripts\python` on Windows in
the commands below.

```bash
.venv/bin/python -B tools/check.py
.venv/bin/python -B -m unittest discover -s tests -v
.venv/bin/python -B -m unittest discover -s examples/adaptation -p 'test_*.py' -v
.venv/bin/python -B -m unittest discover -s examples/analysis-lab -p 'test_*.py' -v
.venv/bin/python -B -m unittest discover -s examples/godot-episode -p 'test_*.py' -v
.venv/bin/python -B -m unittest discover -s examples/design-studies/harbour-of-echoes -p 'test_*.py' -v
```

`tools/check.py` checks local structure, links, schemas and generated metadata;
the test commands check their named deterministic examples. The Godot-example
tests check its report contract. Running its native engine check requires a
separately obtained Godot version; see the
[Godot episode guide](examples/godot-episode/README.md). The
[release guide](docs/releases.md) describes archive preparation and smoke checks.

## Package ownership

`VERSION` and `catalog.json` define release identity and the seven-entry
inventory. If either changes, regenerate derived client projections with
`python tools/render.py` and check them with `python tools/render.py --check`.
Keep marketplace and plugin files derived from the inventory.

Review the source changes before adding an Assay revision. Generate its binding with
`python -B tools/update_assay_binding.py --assay-root ASSAY_ROOT --revision COMMIT --output BINDING_PATH`.
Supply a clean checkout of the exact reviewed commit and a path under
`skills/game-design/assets/` for the new binding. Register the file in
`skills/game-design/scripts/bind_assay.py` and update the
[consumer contract](skills/game-design/references/consumer-and-assay-contract.md).
Verify that the binder reads the affected methods and references from the real
source revision.

Keep maintenance tools and tests outside the seven runtime skill directories.
No installer, automatic download, network callback or global hook runs when a
skill is read. Preserve unrelated work. Client installation and publication are
separate owner actions; a source edit does not authorize either.
