# Unicheck Manage Skills

Agent skills for managers working with Unicheck products. [Manage Soft Skills](skills/manage-soft-skills/SKILL.md)
helps prepare and review skills, scenario skeletons, scenarios, and prompts in Soft Skills.
[Author Library Scenario](skills/author-library-scenario/SKILL.md) guides bilingual scenario authoring, preview,
and private test interviews in Django Admin.

## Optional operator API access

Manage Soft Skills can read library versions, preview changes and save requested drafts without a browser.
Use your own employee account. Each command selects one installation and signs out after its request.

| Target | Cabinet |
| --- | --- |
| `stage` | https://stg.unicheck.ai |
| `unicheck-prod` | https://app.unicheck.ai |
| `skillscreen-prod` | https://app.skillscreen.ru |

Install [uv](https://docs.astral.sh/uv/) on the computer running the agent. Ask the assistant for the
setup command with the installed script's absolute path. Run it yourself in a private terminal under
the same OS account as the agent. From a checkout of this repository, run the following for stage.

```sh
uv run --script skills/manage-soft-skills/scripts/operator_api.py stage setup
uv run --script skills/manage-soft-skills/scripts/operator_api.py stage get state
```

The first command prompts for your login and password with input hidden. The second should return
the publication sequence and active release ID. Replace `stage` in both commands to configure another
target. Repeat `setup` to replace that target's entry or use `forget` to delete it.

Credentials are stored separately per cabinet in macOS Keychain, Windows Credential Manager or
Linux Secret Service. Only enable this on a trusted device where the agent may use that account.
Never paste credentials, session cookies or tokens into chat. If interactive sign-in is required or
the system store is unavailable, use browser access.

## Browser access

Use Django Admin for interviews, paid agent runs and publication. Browser access also works without API setup.

To work directly in Django Admin, the assistant needs browser access to your signed-in Soft Skills
session. We recommend [OpenCode Browse](https://opencode.ai/product/browse). Install its browser
extension and follow the setup instructions to connect Browse to your agent.

If the assistant cannot open the admin, share only the anonymized fields relevant to the edit.
The assistant can prepare values you can paste and show how to check them.

## Install

### Codex plugin

In Codex, open **Plugins**, add `unicheck-ai-dev/manage-skills` as a marketplace, and install
`unicheck-skills` from the `unicheck` marketplace. The equivalent terminal commands are:

```sh
codex plugin marketplace add unicheck-ai-dev/manage-skills
codex plugin add unicheck-skills@unicheck
```

In a new session, select a bundled skill or type `$unicheck-skills:manage-soft-skills` or
`$unicheck-skills:author-library-scenario`.

### Claude Code plugin

Run these commands inside Claude Code:

```text
/plugin marketplace add https://github.com/unicheck-ai-dev/manage-skills.git
/plugin install unicheck-skills@unicheck
```

In a new session, run `/unicheck-skills:manage-soft-skills` or
`/unicheck-skills:author-library-scenario`.

### Standalone skill

With Node.js 22.20 or newer, run:

```sh
npx skills add unicheck-ai-dev/manage-skills --skill manage-soft-skills author-library-scenario --agent codex claude-code --global
```

Keep the agents you use after `--agent`, or omit that flag to choose from the supported agents.
Omit `--global` to install in the current project only.

For a standalone installation, use `$manage-soft-skills` or `$author-library-scenario` in Codex,
or `/manage-soft-skills` or `/author-library-scenario` in Claude Code.

## Use

Ask the assistant to prepare two prompts for testing whether an interview character gives away the
solution, without saving or publishing any changes.

For a new library example, ask the assistant to prepare a bilingual scenario for a chosen skeleton and
candidate level, then preview both languages in the admin.

A manager with publishing permission confirms and publishes the selected changes.
