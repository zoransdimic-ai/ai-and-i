# Methodology Documentation

This directory contains documents related to the methodology, verification, and ethical consent of the "AI and I" project.

- **2026-12-09_decision-log.md** — the project's decisions in the order they were made.
- **2026-12-09_differences-between-parts.md** — how the ChatGPT, Claude, DeepSeek and Gemini parts differ, and the meaning of Serbian values and markers.

- **reports/** — Contains technical verification reports and audits (e.g., PROVERA_DSH.md).

- **statements/** — Contains authentic consent statements from the AI assistants participating in the project.

Note on language: All system and methodological files are in English, except the reports and statements, which are kept in the language they were written in. The original conversations remain in the language in which they were conducted (mostly Serbian, occasionally English).

Note on index values: Some metadata values in index.json and redactions.json (e.g., model descriptions, redaction reasons) remain in Serbian to preserve the integrity of the original export and checksums. They are documented here for clarity: "nije zabeležen u izvozu" means "not recorded in the export".

Note on model self-identification: In their statements, AI assistants may self-identify with specific version names (e.g., "GPT-6.2") that do not exactly match the raw export labels (e.g., gpt-5-...). This is expected, as models often do not know their exact deployment version.

## Status of findings

Reports are kept as they were written. Later changes are recorded here.

- **PROVERA_DSH.md, section 1 (Claude part):** resolved on 2026-12-08. The 234 reasoning blocks that have no text in the export are counted in `thinking_blocks_unreadable`; they cannot be shown, because the export contains only an encrypted signature for them. The 54 removals of web-page text are recorded in `claude/redactions.json`. Every log entry has `conversation_uuid`.
- **PROVERA_DSH.md, section 2 (ChatGPT part):** evaluated by Codex, Work and ChatGPT on 2026-12-08. The numbering, main branches, markers and redaction log were confirmed as correct under `RULES.md` 1.4; `conversation_uuid` was added to every log entry. The remaining differences are explained in `2026-12-09_differences-between-parts.md`.
- **PROVERA_DSH.md, section 3 (DeepSeek part):** the open points (identifiers, sizes of web removals, wording about branches, the number 30 instead of 34) were resolved on 2026-12-08. In 30 DeepSeek JSON fragments an additional `note` field documents the removal of web-page content; it is an archival annotation, not a field from the source export.
- **SAGLASNOST_claude.md:** on 2026-12-09 Claude corrected one sentence about who found its errors, before publication.
- **Third persons in reports and statements:** on 2026-12-09 the author decided that the mention of academician Pavle Savić's granddaughter stays in `reports/PROVERA_DSH.md` and in `statements/SAGLASNOST_deepseek.md`, because it rests on what Pavle Savić himself said publicly in an interview in the magazine *Galaksija*. The author's daughter is not a public person; `statements/SAGLASNOST_claude.md` mentions only that details about her had been removed, without giving any.
- **Gemini part (release v1.1.0):** checked by DeepSeek (DSH) on 2026-12-13, against the export, the rules and the private decisions: no privacy leaks and no unlogged changes were found. Its findings (one wrong message range in a note, two counts, reproducibility of edited attachments across Python versions, and decisions that had to be written down) were resolved the same day and confirmed by a second check.
- **SAGLASNOST_gemini.md:** before publication, at the author's request, one factual detail was corrected: the further processing was done by Claude in the Claude app, not by "Claude Code" as first written. The author informed Gemini of the correction.
