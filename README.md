# Unicheck Manage Skills

Agent skills for managers working with Unicheck products. [Manage Soft Skills](skills/manage-soft-skills/SKILL.md)
helps prepare and review skills, scenario skeletons, scenarios, and prompts in Soft Skills.
[Author Library Scenario](skills/author-library-scenario/SKILL.md) guides bilingual scenario authoring, preview,
and private test interviews in Django Admin.

## Browser access

To work directly in Django Admin, the assistant needs browser access to your signed-in Soft Skills
session. We recommend [OpenCode Browse](https://opencode.ai/product/browse). Install its browser
extension and follow the setup instructions to connect Browse to your agent.

If the assistant cannot open the admin, share only the anonymized fields relevant to the edit.
The assistant can prepare values you can paste and show how to check them.

## Install

### Codex plugin

In Codex, open **Plugins**, add `unicheck-ai-dev/manage-skills` as a marketplace, and install
`manage-soft-skills` from the `unicheck` marketplace. The equivalent terminal commands are:

```sh
codex plugin marketplace add unicheck-ai-dev/manage-skills
codex plugin add manage-soft-skills@unicheck
```

In a new session, select a bundled skill or type `$manage-soft-skills:manage-soft-skills` or
`$manage-soft-skills:author-library-scenario`.

### Claude Code plugin

Run these commands inside Claude Code:

```text
/plugin marketplace add https://github.com/unicheck-ai-dev/manage-skills.git
/plugin install manage-soft-skills@unicheck
```

In a new session, run `/manage-soft-skills:manage-soft-skills` or
`/manage-soft-skills:author-library-scenario`.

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
