# Unicheck Manage Skills

Agent skills for managers working with Unicheck products. [Manage Soft Skills](skills/manage-soft-skills/SKILL.md)
helps prepare and review skills, scenario skeletons, scenarios, and prompts in Soft Skills.
[Author Library Scenario](skills/author-library-scenario/SKILL.md) guides bilingual scenario authoring, preview,
and private test interviews in Django Admin.

## Start with a task

[Install the skills](#install), then tell the assistant what you need in your own words. Here is one example.

> На stage найди сценарий про поставщика в Soft Skills. Покажи, что видит студент и что он
> может выяснить у коллеги. Предложи два варианта первой реплики. Ничего не сохраняй.

With a browser tool, the assistant opens the right admin page and uses your existing session.
If prompted, sign in yourself in the browser the assistant opened. Keep passwords, one-time codes,
cookies and interview links out of chat. No terminal commands or separate API setup are needed after
installation for this workflow.

If the assistant cannot control a browser, it can still prepare a proposal from anonymized fields.
Manage Soft Skills can also use an [optional operator API connection](skills/manage-soft-skills/references/operator-api.md).
Saving a shared draft and starting paid tests require your approval. A publisher confirms publication in Django Admin.

## Install

### Codex plugin

In Codex, open **Plugins**, add `unicheck-ai-dev/manage-skills` as a marketplace, and install
`unicheck-skills` from the `unicheck` marketplace. The equivalent terminal commands are:

```sh
codex plugin marketplace add unicheck-ai-dev/manage-skills
codex plugin add unicheck-skills@unicheck
```

In a new session, describe the task. To select a skill explicitly, type `$unicheck-skills:manage-soft-skills` or
`$unicheck-skills:author-library-scenario`.

### Claude Code plugin

Run these commands inside Claude Code:

```text
/plugin marketplace add https://github.com/unicheck-ai-dev/manage-skills.git
/plugin install unicheck-skills@unicheck
```

In a new session, describe the task. To select a skill explicitly, run `/unicheck-skills:manage-soft-skills` or
`/unicheck-skills:author-library-scenario`.

### Standalone skill

With Node.js 22.20 or newer, run:

```sh
npx skills add unicheck-ai-dev/manage-skills --skill manage-soft-skills author-library-scenario --agent codex claude-code --global
```

Keep the agents you use after `--agent`, or omit that flag to choose from the supported agents.
Omit `--global` to install in the current project only.

To select a standalone skill explicitly, use `$manage-soft-skills` or `$author-library-scenario` in Codex,
or `/manage-soft-skills` or `/author-library-scenario` in Claude Code.
