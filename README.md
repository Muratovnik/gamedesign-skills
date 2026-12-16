<div align="center">

# Game Design

Skills that help AI agents turn game design questions into rules you can play through and test.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Check](https://img.shields.io/github/actions/workflow/status/Muratovnik/gamedesign-skills/check.yml?branch=main&style=flat-square)](https://github.com/Muratovnik/gamedesign-skills/actions/workflows/check.yml)
[![Release](https://img.shields.io/github/v/release/Muratovnik/gamedesign-skills?style=flat-square)](https://github.com/Muratovnik/gamedesign-skills/releases/latest)

[Install](#install) · [Try a prompt](#quick-start) · [Choose a skill](#choose-a-skill) · [Examples](docs/examples.md) · [По-русски](docs/quickstart.ru.md)

</div>

<a id="demonstration"></a>

## Which way opens the gate?

> Evening ferries sleep.<br>
> Ash settles on the rope.<br>
> Salt marks the stones.<br>
> Tide returns the key.

<details>
<summary>Show the answer and see what changes on a phone</summary>

The first letters spell **EAST**. Now translate the puzzle into Russian and
show just one line at a time. The answer, **ВОСТОК**, needs six lines, and
the player can no longer compare their initials at a glance.

In [East Gate](examples/adaptation/README.md#run-the-example), players can
pin lines to a notebook. They still have to spot the pattern and choose a
direction. A wrong guess lets them reread the verse. The next scene remembers
which gate they opened.

</details>

Game Design helps an agent work out what a player can see, what they can
do next and how the game should respond. Use one skill to tune a dodge or
combine several to adapt a puzzle, balance an economy or build a branching story.

## Install

With Node.js and Git, run this in your game project and choose your client.
Install the full set so the links between skills work.

```sh
npx skills add Muratovnik/gamedesign-skills --skill "*"
```

Or choose one of the options below. If you already use the plugin, you can
[skip to the first prompt](#quick-start).

<details>
<summary><strong>Codex</strong> · Plugin or project skills</summary>

Add the marketplace in a terminal, then open `/plugins` in Codex and install
**Game Design** from `game-design-source`.

```sh
codex plugin marketplace add Muratovnik/gamedesign-skills
```

To finish in the terminal instead, run `codex plugin add game-design@game-design-source`.

For just the current project, skip the marketplace and run this instead.

```sh
npx skills add Muratovnik/gamedesign-skills -a codex --skill "*"
```

</details>

<details>
<summary><strong>Claude Code</strong> · Plugin or project skills</summary>

Run these from the game repository to install the plugin for your own use in this project.

```sh
claude plugin marketplace add Muratovnik/gamedesign-skills --scope local
claude plugin install game-design@game-design-source --scope local
```

To install the skill folders directly in your project, use this command instead.

```sh
npx skills add Muratovnik/gamedesign-skills -a claude-code --skill "*"
```

</details>

<details>
<summary><strong>Gemini</strong> · Gemini Apps or Gemini CLI</summary>

**Gemini Apps** · To try the [dodge prompt](#quick-start), extract the
[source ZIP](https://github.com/Muratovnik/gamedesign-skills/releases/latest).
In [Customize → Skills → Create → Upload](https://support.google.com/gemini/answer/17094296?hl=en),
select the `skills/gameplay-design` folder with `SKILL.md` at its root.
Review it and click **Create**. This gives you a single skill for the example.

**Gemini CLI** · Install the full set in the project.

```sh
npx skills add Muratovnik/gamedesign-skills -a gemini-cli --skill "*"
```

Run `/skills reload`, then `/skills list`. If the project already has the
full set in `.agents/skills/`, skip the install command and just reload.

</details>

<details>
<summary><strong>Cursor, GitHub Copilot, OpenCode, Antigravity, Cline or Windsurf</strong> · Project skills</summary>

**Cursor**

```sh
npx skills add Muratovnik/gamedesign-skills -a cursor --skill "*"
```

**GitHub Copilot**

```sh
npx skills add Muratovnik/gamedesign-skills -a github-copilot --skill "*"
```

**OpenCode**

```sh
npx skills add Muratovnik/gamedesign-skills -a opencode --skill "*"
```

**Antigravity**

```sh
npx skills add Muratovnik/gamedesign-skills -a antigravity --skill "*"
```

**Cline**

```sh
npx skills add Muratovnik/gamedesign-skills -a cline --skill "*"
```

**Windsurf**

```sh
npx skills add Muratovnik/gamedesign-skills -a windsurf --skill "*"
```

Several clients share `.agents/skills/`. Check [where the files go](docs/installation.md#project-skills)
before installing a second copy.

</details>

<details>
<summary><strong>Claude on the web</strong> · Try one skill</summary>

Extract the [source ZIP](https://github.com/Muratovnik/gamedesign-skills/releases/latest)
and zip just the `gameplay-design` folder inside `skills/`, including its
references. In [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude),
choose **Plugins → Add → Upload plugin** and upload that ZIP. Use it for
the [dodge prompt](#quick-start). Tasks that use other skills need the full set.

</details>

<details>
<summary><strong>Without Node.js</strong> · Download or clone</summary>

Extract the [source ZIP](https://github.com/Muratovnik/gamedesign-skills/releases/latest)
or clone the repository.

```sh
git clone https://github.com/Muratovnik/gamedesign-skills.git
```

Copy all folders inside `skills/` to your [client’s skills directory](docs/installation.md#project-skills).
Alternatively, give an agent with file access the path to the checkout and
ask it to read `skills/game-design/SKILL.md`. See [using the source directly](docs/installation.md#use-source-files-directly).

</details>

[Check your installation](docs/installation.md) · [Updates and removal](docs/installation.md#update-or-roll-back) · [Compatibility](docs/compatibility.md)

## Quick start

Open a fresh session and paste this. You can try it without a game repository.

> Use `gameplay-design`. An enemy charges for 0.6 seconds before striking a
> tile. The warning appears 0.1 seconds before impact. A dodge takes 0.2
> seconds to clear the tile. Keep the attack speed. When should the warning
> appear? Give me one dodge that works and one that fails. Leave the code alone.

The current warning comes too late even if the player reacts instantly.
One rule to prototype is to show it **0.3 seconds into the charge**.

| Dodge starts | Tile clears | At impact (0.60 s) |
| --- | --- | --- |
| 0.35 s | 0.55 s | The player escapes. |
| 0.45 s | 0.65 s | The hit lands. |

That leaves 0.1 seconds to react. Try it with players to find out whether
they can spot the cue and respond in time.

<a id="what-you-can-do"></a>

## Choose a skill

Start with [Game design](skills/game-design/SKILL.md) when a change crosses
several parts of the game. For a specific decision, go straight to the skill
that handles it.

| Skill | Question to bring | Worked example |
| --- | --- | --- |
| [Game design](skills/game-design/SKILL.md) | How can a translated puzzle keep the same trick on a smaller screen? | [East Gate](examples/adaptation/README.md) |
| [Gameplay](skills/gameplay-design/SKILL.md) | Can players reach safety if the warning is off screen? | [Quay Crossing](examples/design-studies/harbour-of-echoes/quay-crossing.md) |
| [Information](skills/game-information-design/SKILL.md) | Does a hint teach the player to solve the next puzzle? | [Lens workshop](examples/design-studies/harbour-of-echoes/lens-workshop.md) |
| [World and narrative](skills/game-world-narrative-design/SKILL.md) | Who could have learned the secret before this scene? | [The third bell](examples/design-studies/harbour-of-echoes/gamebook.md) |
| [Systems](skills/game-systems-design/SKILL.md) | How can a player recover after losing access to a resource? | [Resource studies](examples/systems-studies/README.md) |
| [Participation](skills/game-participation-design/SKILL.md) | What happens when one player declines a shared action? | [Shared play](skills/game-participation-design/references/shared-play.md) |
| [Content](skills/game-content-design/SKILL.md) | Do two encounters still play differently after you strip away the artwork? | [Repertoire](skills/game-content-design/references/repertoire.md) |

<a id="documentation"></a>

## Explore the examples

- [Godot](examples/godot-episode/README.md) · Compare two recovery times to see when a dodge becomes possible.
- [Ink](examples/ink-episode/README.md) · Follow a branching scene, save a choice and resume the story.
- [Python](examples/adaptation/README.md#run-the-example) · Pin the six Russian lines, open the gate and follow the saved direction to the ferry.

[All examples](docs/examples.md) · [Research](docs/late-comparison.md) · [Design decisions](docs/decisions.md) · [Skill inventory](catalog.json)

<a id="limits"></a>

For tasks that also use [Assay](https://github.com/Muratovnik/assay), see
[when to bring it in](skills/game-design/references/consumer-and-assay-contract.md).

<a id="contributing"></a>
<a id="license"></a>

## Contributing and license

[Privacy policy](docs/privacy.md) · [Support and bug reports](https://github.com/Muratovnik/gamedesign-skills/issues)

[Contributing guide](CONTRIBUTING.md) · [MIT License](LICENSE) · [Plugin schema notices](NOTICE.md)
