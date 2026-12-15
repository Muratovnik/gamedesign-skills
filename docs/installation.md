# Install and use Game Design

Choose one route per project. The skills work together through relative links,
so keep all skill folders side by side. You only need Python or a game engine
to run examples that use them.

- **[Project skills](#project-skills)** for a game repository, including one shared by several clients.
- **[Native plugin](#install-from-github)** for Codex or Claude Code to manage the complete set.
- **[Source directory](#use-source-files-directly)** for working offline or reading a specific revision.

## Project skills

From the game repository, use Node.js and Git to install the full set with
[Skills CLI](https://github.com/vercel-labs/skills). Choose your client when
prompted, or use one of the [client commands](../README.md#install).

```sh
npx skills add Muratovnik/gamedesign-skills --skill "*"
npx skills list
```

For a project with several clients, check the
[installation directories](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)
first. Clients that read the same folder can use one copy.

| Client | Project folder |
| --- | --- |
| Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, Antigravity, Cline | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Windsurf | `.windsurf/skills/` |

**Manual installation.** Extract the [source release](https://github.com/Muratovnik/gamedesign-skills/releases/latest)
and copy the contents of `game-design/skills/` into the appropriate folder
above. Keep the references and scripts with each skill. For example, in
Cursor you should see `.agents/skills/gameplay-design/SKILL.md` and
`.agents/skills/gameplay-design/references/`.

**Check the result.** Match the installed Game Design skills against the
`name` fields in the [catalog](../catalog.json) for the version you installed.
Start a fresh session. In [Gemini CLI](https://geminicli.com/docs/cli/skills/),
run `/skills reload`
and `/skills list`. If a skill appears twice, check both the plugin and
project folders before removing either copy.

**Web previews.** [Gemini Apps](https://support.google.com/gemini/answer/17094296?hl=en)
and [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
can import an individual skill. The [quick start](../README.md#quick-start)
uses only `gameplay-design`. An isolated upload loses the links to the
other skills. Use a project or plugin for work across skills.

## Install from GitHub

Use a plugin-capable Codex or Claude Code CLI. The public repository contains
both marketplace manifests, so no source archive or manual checkout is needed
for this route. These shell commands also work in Windows PowerShell.
Before installing, inspect an existing `game-design-source` marketplace or
`game-design` plugin to avoid replacing a differently owned registration.

### Codex

```bash
codex plugin marketplace add Muratovnik/gamedesign-skills
codex plugin add game-design@game-design-source
codex plugin list --marketplace game-design-source --json
```

Confirm the installed identity and the skill inventory. The Codex marketplace
registration and plugin installation are client-managed, not scoped to one game
repository. To control whether the plugin is enabled in a trusted repository,
use the [project configuration](#codex-registered-local-marketplace) below.

### Claude Code

Run these commands from the game repository. The `local` scope installs the
plugin for your use in this project.

```bash
claude plugin marketplace add Muratovnik/gamedesign-skills --scope local
claude plugin install game-design@game-design-source --scope local
claude plugin list
claude plugin details game-design
```

Check that the intended plugin and skills are listed, then start a fresh
session. Do not replace another provider's registration.

The native GitHub-source format is described in
[Codex plugin packaging](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli)
and [Claude Code marketplaces](https://code.claude.com/docs/en/plugin-marketplaces#host-your-marketplace).
The project's recorded native lifecycle checks use **local sources** on Linux;
they do not yet qualify the GitHub-source commands or native Windows
installation. See [compatibility](compatibility.md#native-client-qualification).

## First use

Open a new session. Name the appropriate skill and supply a game artifact,
intended change and allowed actions. To try a method without a game repository:

> Use Game Design's `gameplay-design` skill. An enemy charges for 0.6 seconds
> and strikes one tile, but its warning appears only 0.1 seconds before
> impact. Revise the warning and player-response rules. Give exact timing,
> legal responses and a failure case. Do not change code.

This is an example prompt, not a recorded model run or a player playtest. The
[Russian quick start](quickstart.ru.md) gives the same first-use route.

## Use source files directly

Start with an authorized checkout or download the
[v0.3.0 source archive](https://github.com/Muratovnik/gamedesign-skills/releases/tag/v0.3.0)
and extract it. For an archive, verify its checksum against the accompanying
`SHA256SUMS`. Keep the full `game-design/` directory in a
location you own, outside client caches. Record `VERSION` and the archive
checksum or checkout commit; a version label alone does not identify edits in a
checkout.

The commands below use Bash. Replace these example paths with the actual source
and game locations; keep the quotes if a path contains spaces:

```bash
GAME_DESIGN_ROOT="/absolute/packages/game-design-0.3.0/game-design"
GAME_ROOT="/absolute/my-game"
```

In Windows PowerShell, use `$GameDesignRoot` and `$GameRoot` instead of the
Bash variables, or put the actual absolute path in quotes:

```powershell
$GameDesignRoot = "C:\packages\game-design-0.3.0\game-design"
$GameRoot = "C:\projects\my-game"
```

For direct source use, give the authorized text reader those two roots, the
current game artifact, the intended change and relevant permissions. Have it
read the applicable `skills/<name>/SKILL.md` and conditional references. This
route requires no client registration. To stop using it, remove the source path
from the consumer's active instructions; delete only a source copy you own.

## Advanced: register a local source directory

Use the following commands only when you have an extracted source directory
that you want the native client to register, rather than the GitHub
marketplace above.

Both generated marketplaces expose **`game-design@game-design-source`**. Their
`./` source is the package root, so a native manager receives the whole bundle.
`tools/render.py` owns both marketplace files and plugin manifests;
`catalog.json` and `VERSION` own inventory and release identity. Do not edit a
generated marketplace to make an installed copy appear to be a second package.

Before adding or changing a registration, list the client's marketplaces and
plugins. Confirm that any existing `game-design-source` and `game-design` entry
belongs to this package and has the expected source, scope and revision. Resolve
a foreign same-name entry, second provider or modified installed files with its
owner before proceeding. Keep local changes outside managed caches. Native
registrations and caches can be shared across projects: replacing their source
requires ownership of the affected uses, even when a project's enable setting
is local. Keep using a separate explicit source while such a conflict is open.

These procedures use the Codex CLI **0.159.2** interface and the documented
Claude Code **v2.1.289** interface. The latter supports
[validating a root containing both manifests](https://code.claude.com/docs/en/plugins/cli-reference#validate-a-directory).
Recorded fresh Ubuntu/Linux checks exercised install, exact skill inventory,
disable/re-enable, source replacement, rollback, removal, preservation
of an unrelated registration, execution of the installed observation resource,
and reopening of its report.
The [compatibility record](compatibility.md#native-client-qualification) names
the tested source and boundary. Manager evidence does not establish model
selection, adherence or another operating system. Run the relevant `--version` and
subcommand `--help` before applying these commands to a different build.

### Codex: registered local marketplace

This route uses Codex's configured marketplace registry and managed plugin
cache. Its CLI has no installation `--scope` flag. Run from the game repository:

```bash
cd "$GAME_ROOT"
codex plugin marketplace list --json
codex plugin list --json
codex plugin marketplace add "$GAME_DESIGN_ROOT" --json
codex plugin add game-design@game-design-source --json
codex plugin list --marketplace game-design-source --json
```

Check the returned source and installed identity before starting a fresh
session. In this build skill names are namespaced, for example
`game-design:game-systems-design`; metadata records source path and enabled state.
The qualifier compared the complete runtime file set and hashes.
The generated `.agents/plugins/marketplace.json` makes the package
available; installation remains an explicit native action. This uses the
[Codex local marketplace format](https://developers.openai.com/plugins/build/plugins#marketplace-metadata)
and commands exposed by `codex plugin --help`.

For a trusted game repository, merge this table into its `.codex/config.toml`,
preserving other settings:

```toml
[plugins."game-design@game-design-source"]
enabled = true
```

Set the value to `false` to disable the package for that repository. Project
configuration is loaded only for trusted projects; a disabled plugin may still
have cached files. This setting does not remove text already in a conversation.
The native
[project enable rules](https://developers.openai.com/plugins/build/plugins#enable-or-disable-a-plugin-for-a-repo)
apply to that repository; the registry and cache remain client-owned.

To remove this owned registration and cache:

```bash
codex plugin remove game-design@game-design-source --json
codex plugin marketplace remove game-design-source --json
```

Remove the corresponding project table only if this installation owns it. Keep
other configuration and the saved source copies. Re-list the native inventory
and check a fresh session for activation through another provider.

### Claude Code: local scope in the game repository

Use `local` for this user in this game repository. It writes the repository's
`.claude/settings.local.json`; `project` would share the declaration and `user`
would apply across projects. Keep the same scope throughout the lifecycle. The
[native scope rules](https://code.claude.com/docs/en/discover-plugins) explain
precedence when another scope already enables the package.

```bash
cd "$GAME_ROOT"
claude plugin marketplace list
claude plugin list
claude plugin validate "$GAME_DESIGN_ROOT"
claude plugin marketplace add "$GAME_DESIGN_ROOT" --scope local
claude plugin install game-design@game-design-source --scope local
claude plugin list
claude plugin details game-design
```

Check the plugin identity and local scope. The component inventory should
match the [catalog](../catalog.json) for the installed version.
The validator checks the package structure. Start a fresh session to check
which skills the client makes available. The package uses a
[relative source in a local marketplace](https://code.claude.com/docs/en/plugin-marketplaces#write-relative-paths-from-the-marketplace-root).

In this build native listing may expose `readFromFolder` for the effective
local source and `installPath` for a separate cache. Verify the effective files;
`details` can still describe disabled components. A disabled metadata entry
does not establish exclusion from a fresh model session.

The [native lifecycle commands](https://code.claude.com/docs/en/plugins/cli-reference)
for this scope are:

```bash
claude plugin disable game-design@game-design-source --scope local
claude plugin enable game-design@game-design-source --scope local
```

Run the command for the desired state, then start a fresh session. To remove:

```bash
claude plugin uninstall game-design@game-design-source --scope local --keep-data
claude plugin marketplace remove game-design-source --scope local
```

Remove the marketplace only after checking its other consumers: removing its
last declaration can uninstall its remaining plugins. `--keep-data` preserves
plugin data during the explicit uninstall; the game and saves should already
live in the consumer's workspace. Do not delete client state directories by
hand. Re-list the inventory and check a fresh session for other activation
routes.

For a session-only development load, use the native alternative
`claude --plugin-dir "$GAME_DESIGN_ROOT"`. End that session and omit the flag to
stop that route. This can take precedence over an installed package of the same
name, so it is not evidence that registration works.

## Update or roll back

**Project skills.** For a Skills CLI install, use `npx skills list` to check
the project, then use the [CLI update or remove commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
for all Game Design skills. For a manual copy, back up the Game Design
folders and replace them together. Leave any unrelated skills in place.

**Native plugins.** For GitHub-backed installations, the clients expose marketplace refresh
commands (`codex plugin marketplace upgrade game-design-source` and
`claude plugin marketplace update game-design-source`). Claude Code also
offers `claude plugin update game-design@game-design-source --scope local`.
Check the installed revision and skills again after updating; a marketplace
refresh alone is not evidence that the installed files changed. These commands
refresh the configured source, not an arbitrary earlier tag. Record an immutable
source revision and retain the older source for an exact rollback. Do not refresh
unrelated marketplaces. The recorded project qualification covers local-source
replacement, not GitHub upgrade.

To remove a GitHub-backed registration you own, first verify that no other
consumer needs the marketplace. For **Codex**, use:

```bash
codex plugin remove game-design@game-design-source
codex plugin marketplace remove game-design-source
```

For **Claude Code** using the `local` scope selected above, use:

```bash
claude plugin uninstall game-design@game-design-source --scope local --keep-data
claude plugin marketplace remove game-design-source --scope local
```

Re-list the installed plugins and marketplaces and check for another active
provider. Removal of the plugin does not roll back game artifacts or saves.

### Local-source replacement and rollback

For either client, retain the earlier source, matching Assay selection, native
inventory and relevant settings outside managed roots before changing them.
Review the new release's methods, resources and dependency delta. Extract it to
a new directory and verify its checksum; keep the old directory intact.

For the local-source routes above, replace a registration explicitly:

1. Confirm ownership of the existing identity and its affected scopes. Disable
   it, then use the client removal commands above for that exact identity and
   marketplace. Stop if the native manager reports a conflict or partial failure.
2. Set `GAME_DESIGN_ROOT` to the new validated directory. Repeat that client's
   add/install sequence with the same identity and scope. Restore the intended
   enabled setting, including an intentionally disabled state.
3. In a fresh session, verify the source/revision, full skill inventory and
   required sibling reads. If verification fails, remove the failed registration
   and repeat the same sequence with the retained source and its Assay revision.
   Restore only the settings this change owned.

This replacement route handles rollback and same-version development copies
without relying on a cache refresh to imply different bytes. If the old copy
predates native packaging, remove the new registration and return to its
explicit-source route. Package rollback does not undo changes to game artifacts
or save formats; use the game's recovery path for those.
