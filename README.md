<div align="center">

# Game Design

A plugin for Codex and Claude Code with game design skills that work together to turn design questions into rules you can prototype.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Check](https://img.shields.io/github/actions/workflow/status/Muratovnik/gamedesign-skills/check.yml?branch=main&style=flat-square)](https://github.com/Muratovnik/gamedesign-skills/actions/workflows/check.yml)
[![Release](https://img.shields.io/github/v/release/Muratovnik/gamedesign-skills?style=flat-square)](https://github.com/Muratovnik/gamedesign-skills/releases/latest)

[Install](#install) · [Try a prompt](#quick-start) · [Browse the skills](#what-you-can-do)

</div>

## What you can do

**The warning flashes, the player dodges, and the attack still lands. Is there enough time to react?** Give [Gameplay design](skills/gameplay-design/SKILL.md)
the attack and dodge timings. Ask for a revised timeline that shows when the
player sees the cue, what they can do, and when each response stops working.

Choose the skill for the decision in front of you.

| Skill | Question to bring |
| --- | --- |
| [Gameplay](skills/gameplay-design/SKILL.md) | Where can the player move to escape a sweeping attack? |
| [Information](skills/game-information-design/SKILL.md) | Which clues should players be able to revisit before choosing a route? |
| [World and narrative](skills/game-world-narrative-design/SKILL.md) | What happens when the player returns after the town has evacuated? |
| [Systems](skills/game-systems-design/SKILL.md) | How can players recover after spending their last repair kit? |
| [Participation](skills/game-participation-design/SKILL.md) | What happens to a co-op objective when a player leaves and returns? |
| [Content](skills/game-content-design/SKILL.md) | Which encounters should introduce a new enemy, and which should combine it with others? |
| [Game design](skills/game-design/SKILL.md) | Which rules and clues need to change when this puzzle moves to a smaller screen? |

## Demonstration

In [East Gate](examples/adaptation/README.md), a translated puzzle shows one
line at a time. Players can pin the lines, read their first letters together,
and use the direction they spell to open the gate. The [example guide](docs/examples.md)
links to this playable adaptation and other studies.

## Install

Use a CLI with plugin support. If you already have a Game Design registration,
check its [source and scope](docs/installation.md) before adding another.

**Codex**

```sh
codex plugin marketplace add Muratovnik/gamedesign-skills
codex plugin add game-design@game-design-source
codex plugin list --marketplace game-design-source --json
```

**Claude Code** · Run from your game repository to install for your use in
that project.

```sh
claude plugin marketplace add Muratovnik/gamedesign-skills --scope local
claude plugin install game-design@game-design-source --scope local
claude plugin details game-design
```

Confirm that the installed plugin lists the Game Design skills, then open a
fresh session. The [installation guide](docs/installation.md) also covers
updates and removal. The recorded native install checks used a
[local source directory on Linux](docs/compatibility.md#native-client-qualification).
For that route, see [local source registration](docs/installation.md#advanced-register-a-local-source-directory).

**Use the files directly** · Clone the repository or download the
[source release](https://github.com/Muratovnik/gamedesign-skills/releases/tag/v0.3.0).
Give your agent the source path, the game root if you have one, and the
applicable [skill file](#what-you-can-do) to read. See
[direct source use](docs/installation.md#use-source-files-directly) for archive setup.

## Quick start

In a fresh session, send a prompt like this.

> Use Game Design's `gameplay-design` skill. An enemy charges for 0.6 seconds
> before striking. The warning appears 0.1 seconds before impact, and the
> player's dodge takes 0.2 seconds to clear the target tile. Revise the
> warning timing and give me a case to test. Leave the game code as is.

One design to prototype would show the warning 0.3 seconds before impact.
A dodge started 0.15 seconds before impact should still get hit, since the
player needs 0.2 seconds to clear the tile. The timings give you a concrete
boundary to test in the game.

## Documentation

[Russian quick start](docs/quickstart.ru.md) · [Package inventory](catalog.json) ·
[Design decisions](docs/decisions.md) · [Research](docs/late-comparison.md)

<a id="limits"></a>

For dependency and client support details, see [compatibility](docs/compatibility.md).
Tasks that also need [Assay](https://github.com/Muratovnik/assay) are covered by
the [consumer contract](skills/game-design/references/consumer-and-assay-contract.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for source ownership and maintainer checks.

## License

The package is available under the [MIT License](LICENSE). Technical
plugin-schema material has the additional terms described in [NOTICE.md](NOTICE.md).
