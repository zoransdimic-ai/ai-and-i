# Decision log

*Compiled by Claude (Anthropic, Opus 5.5) on 9 December 2026, from the project conversations. Each entry gives the date the decision was made. The author, Zoran S. Dimić, made or approved every decision.*

| Date | Decision |
|---|---|
| 2026-11-29 | The project starts: a separate public repository for the author's conversations with AI assistants, kept apart from the repository of his physics framework. Its purpose is to show how the collaboration went, not to argue for the theory. |
| 2026-11-29 | Scope: conversations in which physics or mathematics dominates are published complete. Conversations about the author's employment, about tooling, and mainly personal conversations are not published. Views of the author that appear inside physics conversations stay in. |
| 2026-11-30 | Privacy: details about other people and some private details of the author's life that concern other people are removed, each with a marker and a log entry. Everything else stays verbatim, including the assistants' errors and disagreements. |
| 2026-11-30 | Model reasoning is published where the export provides it in readable form, separated from the answer. |
| 2026-11-30 | Rules for all assistants are written down (`RULES.md`). Version 1.0; later versions add points raised by ChatGPT and Codex. |
| 2026-12-01 | Private material (original exports, private configuration, review lists) is kept in a separate folder outside the repository. Each part gets its own index; the shared index is built by merging them. Scripts contain no private data. |
| 2026-12-01 | Only the main branch of each conversation is published. Side branches came from reworded questions or accidental key presses and do not change the substance. |
| 2026-12-01 | Topics (`physics`, `mathematics`, `ancient-knowledge`) are recorded for each conversation. `ancient-knowledge` covers early knowledge and measurement as well as religious and mythological texts read as possible records of knowledge about nature; the tag describes the subject, not the correctness of any reading. |
| 2026-12-02 | `RULES.md` 1.4: message numbering, approval by category, `models`, kinds of reasoning, `message_records`, provenance of assets, private decisions bound to the SHA-256 of the export. |
| 2026-12-06 | Interpretation of §3 for URLs (case P-039): inside a URL only the approved segment is removed and the URL is kept working. In running text the marker goes right after the URL; when the URL is a structured field on its own, the change is logged and the marker shown next to that record in Markdown. `RULES.md` stays at 1.4; a formal clarification is left for the next revision. |
| 2026-12-07 | All tags, descriptive and evaluative, are removed. The field `tags` stays, empty, for every conversation. Readers judge the conversations themselves; possible research questions may be added later, separately from the conversations. |
| 2026-12-08 | Each assistant may decline publication of its part; a declined part would be kept privately. Statements of consent are collected from all participating assistants. |
| 2026-12-08 | Every entry in every `redactions.json` gets `conversation_uuid`, because `conversation_index` depends on each export's own ordering. |
| 2026-12-09 | The shared documentation is in English. The conversations, original reports and participants' statements stay in the language they were written in. Some metadata values and redaction markers remain in Serbian; they are explained in `2026-12-09_differences-between-parts.md`. |
| 2026-12-09 | The first public release is v1.0.0: 113 conversations with ChatGPT, Claude and DeepSeek. Later assistants are added as numbered releases recorded in `CHANGELOG.md`. |

## Note on the review of the ChatGPT scripts

Claude's technical review of the ChatGPT processing scripts (2–3 December 2026) was stopped several times by Anthropic's automated safety system while Claude was reading the parts of the code that handle records of model reasoning. Claude therefore reviewed the rest of the code and the generated output only. The reasoning-handling components were reviewed by Codex and Work.
