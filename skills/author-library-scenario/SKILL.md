---
name: author-library-scenario
description: Create, adapt, and verify bilingual Unicheck Soft Skills library scenarios in Django Admin. Use for a new scenario example, an example for another candidate level, changes to a scenario, or a new skeleton with its first example.
---

# Author a Soft Skills library scenario

Use the manager's language for discussion and prepare both RU and EN versions. A library example sets the difficulty, length, and density that scenario generation uses for the selected candidate levels.

## Find the example and its skeleton

Use the scenario list for the target in the task, admin link or conversation. Open [stage](https://stage-admin.unicheck.ai/soft-skills/scenario/), [Unicheck production](https://admin.unicheck.ai/soft-skills/scenario/) or [SkillScreen production](https://admin.skillscreen.ru/soft-skills/scenario/) in the connected browser. Ask which brand if production is ambiguous.

If sign-in is required, let the manager sign in privately in that browser, then resume on the selected host. Never request credentials, codes or session data in chat. Without browser or admin access, use only the necessary anonymized inputs to prepare paste-ready fields and verification steps.

1. Establish the candidate levels and the behavior the scenario should elicit. Ask only for missing details. Use fictional cases and keep interview access links in the browser.
2. In **Сценарии** and **Каркасы сценариев**, read the published example, the latest shared draft, and nearby examples at the target levels. Check the skeleton's **Механика**, **Навыки**, and **Осложнения**, and each skill's behavior signals and pressure flag in **Навыки**. Reuse a suitable skeleton. For a materially different situation or skill combination, use **Создать каркас** and set the same two or three skills and at least three corresponding complications in RU and EN. Prepare its first example alongside it.
3. Edit the existing card for a revision. For a new example, open the relevant skeleton version and use **Создать сценарий по этой версии каркаса**, or open a similar scenario and save a copy under a distinct key. For a copy, fill **Новый ключ сценария** with a unique key such as `handoff-middle`. A new scenario form can derive the key from the English title. Leave existing keys intact.

## Fill the scenario form

| Admin section | What to write and check |
| --- | --- |
| **Параметры интервью** | Set the skeleton, suitable candidate levels, and duration. Use **Под давлением** if any assessed skill requires work under pressure. Use the same settings for RU and EN. |
| **Что увидит кандидат** | Write a neutral title and a briefing of about 90 words per language with the candidate's role, goal, deadline, participants, and number of hidden problems. Keep the actual conflict details, secret, and solution for the conversation. Use neutral forms of address and relative dates or `{date}` and `{weekday}` placeholders. |
| **Персонажи** and **Скрытые проблемы** | Give each character a short persona with a goal, a relevant constraint, and the facts they can supply. For a secret, specify its holder and a concrete reveal condition in the hidden-problem row and the holder's persona. Let the candidate make the decisions using facts elicited in chat and general workplace judgment. |
| **События** | Give each event one new fact or demand. Use character names from the corresponding language. Schedule the last event by the earlier of two thirds of the duration and five minutes before the end. In a 15-minute interview, that is minute 10. |
| **Развязки** | Describe what a successful outcome looks like and what new prompt or fact could unblock a stalled conversation while leaving the decision to the candidate. |
| **Критерии оценки** | Select one criterion per skeleton skill in the same order in both languages. Describe weak and strong behavior observable in the chat and give the candidate a real opportunity to demonstrate each of the skill's three signals. |

For an entry-level example, prefer two characters, one piece of work, one clear tension, and one hidden problem. Peer leadership can mean guiding one colleague on a task. For middle and above, a third character and competing constraints can be appropriate. A lead example can involve team coordination. Choose the levels supported by the decisions the scenario actually requires.

## Preview, save, and test

1. Use **Посмотреть глазами кандидата** to preview both languages without saving. Check that the task and deadline are clear and that the secret, solution, and scoring cues remain hidden. For a writing request, present the proposed values and verification results. Use **Сохранить черновик** only when asked to save and add a comment stating the purpose. If the shared draft changed, preserve the proposed text, reopen the latest version, and reconcile before saving.
2. Open **Проверить сохранённую версию**. Under **Состав правок**, add only the dependent drafts required for this scenario through **Добавить или убрать другие черновики**. This can include the new or changed skeleton and any required skill drafts. Everything else comes from the current publication. Recheck **Что изменится** and resolve validation errors before testing.
3. With the manager's approval for model calls, use **Проверить без публикации**. Choose the requested scenario and the manager's own test vacancy in RU or EN. Choose **Пройти пример** to check the authored case or **Сгенерировать для вакансии** to check adaptation. A test covers the language of its vacancy. Inspect the prepared scenario before starting the timer. After the run, check the status and the assessment in **Тестовые интервью**. After a timeout or interrupted request, check the test history before starting another run.

Report the installation, scenario key, levels, saved and selected versions, and results by language and test mode. Identify which checks actually ran and what still needs review. Recheck the selected versions after a draft changes. Leave publication to the manager with publishing permission.
