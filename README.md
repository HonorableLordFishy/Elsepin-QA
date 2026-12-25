# Elsepin QA

Independent public workspace for investigating the [18 historical UI failures](qa/failures.csv) without changing the Elsepin release repository. Start with the **[copyable prompts](qa/PROMPTS.md)** and [handoff](qa/HANDOFF.md).

| What you need | Where to go |
| --- | --- |
| Run the original 18 by name | [Validate Elsepin](https://github.com/N3moStudio/Elsepin-QA/actions/workflows/validate-native.yml) → Run workflow → `qa-18` |
| Avoid repeating work | [Run plan and evidence commands](qa/PLAN.md) |
| Check UI decisions and screenshots | [Scorecard](qa/REVIEW.md) · [Design guide](docs/ELSEPIN-STYLE.md) · [Approved references](docs/design) |
| Use skills in Freebuff and FreeCode | [Skills and provenance](qa/SKILLS.md) · [Skill files](.agents/skills) |
| Track jobs | [QA Actions](https://github.com/N3moStudio/Elsepin-QA/actions) |

The starting app, extensions and XCTest sources come from the [review snapshot at 49dc853](https://github.com/N3moStudio/Elsepin/tree/49dc85319b5c33fefc69de608d5d8d68e4f0450d). No upstream Git history, website, Codemagic configuration, publishing workflows, signing material or private film were imported. Historical docs reference the original project. [QA instructions](AGENTS.md) govern this workspace.

Ordinary pushes run source checks. Native simulator validation is manual, with read-only workflow permissions, standard hosted runners and up to two simultaneous simulator jobs. The workflows do not publish releases. A public repository means branches, logs and artifacts can be seen by others. Keep fixtures synthetic.

[Credits](NOTICE.md) · [License](LICENSE) · [MIT notices](LICENSE-MIT) · [Scope](NEW-ADDITIONS-LICENSE.md) · [Third-party notices](LICENSES.txt)
