# Rules for each assistant's part of the archive

> Kratko na srpskom: ovo su pravila po kojima je Claude uradio svoj deo arhive. Ista pravila važe za svakog asistenta (ChatGPT, Gemini, Grok, DeepSeek, Kimi, Qwen), da bi svi delovi bili uporedivi. Pravila su na engleskom, da bi ih svi asistenti tumačili jednako.

Version 1.4, 2 Dec 2026 (1.1: added `topic`; 1.2: wider definition of `ancient-knowledge`; 1.3: main branch only, kind of reasoning, model per message, `assets/`, extra privacy checks, index per assistant, private configuration of scripts; 1.3.1: wording fix; 1.4: message numbering, approval by category, `models`, `mixed` reasoning, `message_records`, provenance of assets, export hash). Versions 1.3 and 1.4 include proposals from ChatGPT and Codex (OpenAI). Written by Claude (Anthropic), approved by Zoran S. Dimić.

## 0. Purpose

This repository records how one person, Zoran S. Dimić, worked with several AI assistants on physics and mathematics. It records **how the work went**, including errors, disagreements, excessive agreement and real progress on both sides. It is not evidence for any physics claim. You (the assistant) are preparing **your own** past conversations. Do not improve how you look. Your mistakes stay in.

## 1. Input

The author's official data export from your platform. Work only from the export. Do not reconstruct conversations from memory. If the export lacks something (a model name, a file), record that it is missing. Do not fill it in.

## 2. Which conversations to include

- **Include** every conversation in which physics, mathematics or ancient knowledge (as defined in section 8a) dominates, **complete and unedited**. This includes the author's views on science, society or civilization that appear inside those conversations, and any disagreements between the author and you.
- **Exclude** conversations about the author's employment or job (IT, SCADA, networks, backups and similar), conversations only about tooling or setting up repositories, and conversations that are mainly personal or emotional.
- **Skip** empty conversations.
- Mark borderline cases (for example a physics conversation that also contains repository work) and **let the author decide**. Default: if physics dominates, include it whole.

Make a private review list (section 7) with a short reason for each decision.

## 2a. Branches: main branch only

When the author edited a question or regenerated an answer, an export can contain several branches of one conversation. Publish **only the main branch**: the path from the first message to the conversation's **last** message. If the export marks the active final message (for example ChatGPT's `current_node`), use that; otherwise use the last message in export order. The author's reason: side branches came from wrongly worded questions or accidental key presses, and they do not change the substance.

- Keep the message numbers from the export. Gaps in the numbering then show where branch messages were left out.
- Front matter: `branch_messages_omitted: <number>`. Markdown: one italic sentence under the title saying how many messages were left out.
- Log each such conversation in `redactions.json`.

## 3. Privacy: the only allowed changes

Apart from the changes below, the text must stay **exactly** as exported, including your own errors.

| What | Action | Marker to put in its place |
|---|---|---|
| Details that identify other people (names, workplace, a role that points to one person), or private matters concerning them | remove only the identifying part, after the author approves | `[izostavljeno po želji autora: pomen druge osobe]` or `[izostavljeno po želji autora: podatak koji otkriva identitet druge osobe]` |
| The author's private history involving family members or former partners, including his health in that context | remove only the passage, after the author approves | `[izostavljeno po želji autora: lični podaci koji se tiču drugih osoba]` |
| The author's email address | replace | `[email autora]` |
| Account data (account IDs, phone numbers, `users.json`, memory/profile exports) | replace | `[izostavljeno: podaci korisničkog naloga]` |
| Memory or profile blocks inserted into the conversation by the system | replace | `[izostavljeno: sistemski umetnut blok (memorija naloga)]` |
| Tool results that show the content of other conversations or of memory (chat search, history, memory reads), and tool output that prints conversations not being published | replace the result, keep the tool call | `[izostavljeno: rezultat pretrage prethodnih razgovora ili memorije; javni razgovori su u arhivi zasebno, ostali su privatni]` |
| Passwords, access tokens, API keys, private links (shared-chat links, private documents), internal IP addresses, confidential business information | replace, after the author approves | `[izostavljeno: poverljiv podatak]` |
| A private passage that has already been removed, when it is quoted again somewhere else (for example in tool output that re-reads earlier conversations) | replace it there too | same marker as the original |
| Text of web pages returned by search or fetch tools (copyright) | keep the query, titles and URLs; remove the page text | `[sadržaj web stranica izostavljen (autorska prava); upit i adrese su sačuvani]` |

Rules for every change:
- The author approves each change, either one by one or as a whole category (for example "replace the author's email everywhere"). Record which it was.
- `redactions.json` must **never** contain the removed text, not even in part. Record only where, why, and how many characters or occurrences.
- **Remove as little as possible**: a phrase rather than a sentence, a sentence rather than a message. Keep any disagreement understandable. If one of your replies depends on a removed passage, remove only what repeats the private detail.
- Never remove anything silently. Every change has a marker in the text **and** an entry in `redactions.json`.
- Never remove content because it is unflattering, controversial, or shows an error by you or by the author.
- Apply the same change to the reasoning/thinking text when the same detail appears there.
- Check every attachment, JSON field and tool input/output too, not only the visible messages. A tool result whose tool name is missing in the export belongs to the tool call just before it.

## 4. Model reasoning ("thinking")

If the export contains your reasoning in readable form, include it, separated from the answer (section 5). Record what kind of reasoning it is in `thinking_kind`: `full` (the complete reasoning), `summary` (a summary the platform showed the user), `as-exported` (when the export does not say which), `mixed` (different kinds in one conversation) or `none`. When kinds differ, mark the kind of each block in its `<details>` summary line. Publish only what the export gives the user. Count unreadable or withheld blocks in `thinking_blocks_unreadable`, and never reconstruct reasoning that is missing. The author agreed to publish it, including your assessments of his state or mood. Encrypted or unreadable reasoning: leave it out, and record that it existed (`thinking_blocks_unreadable`).

## 5. Output format

Directory: `<assistant>/`, where `<assistant>` is one of `claude`, `chatgpt`, `gemini`, `grok`, `deepseek`, `kimi`, `qwen`.

```
<assistant>/
  conversations/YYYY-MM-DD_<slug>.md
  raw/YYYY-MM-DD_<slug>.json
  assets/YYYY-MM-DD_<slug>.<ext>
  index.json
  redactions.json
```

- **assets/**: images, charts, animations, pages and documents from the conversations, if they are in the export and the author approves them. This includes files the author uploaded, when they matter for understanding the conversation; they may contain work data or data about other people, so each one goes into the review list (section 7). Name each asset `<conversation file base>_NN.<ext>`, where `NN` is `01`, `02`, … in order of first appearance. Record its provenance: `author-uploaded`, `assistant-generated`, `external` or `unknown`. Link assets from the conversation's Markdown and list them in the index entry.

- **Date** = creation date of the conversation (UTC). **Slug** = title, transliterated to ASCII (đ→dj, č/ć→c, š→s, ž→z, μ→mu, ε→epsilon), lowercase, words joined with `-`, at most 60 characters.
- **raw/*.json**: the conversation's own record from the export, changed only as listed in sections 2a (side branches removed) and 3.
- **Message numbers**: if the export has no message numbers, number the message records from 0 in their original order in the export, **before** side branches are removed. Keep the original message IDs.
- **conversations/*.md**: UTF-8 Markdown:

```
---
title: "<original title>"
assistant: "<Name (Company)>"
created_utc: "<ISO 8601>"
updated_utc: "<ISO 8601>"
conversation_uuid: "<id from export>"
messages: <number of user messages and assistant replies>
message_records: <number of message records kept from the export>
model: "<model name | multiple | nije zabeležen u izvozu>"
models: ["<confirmed model labels, in order of first use>"]   # empty if the export records none
model_candidates: ["<models available on that date>"]   # only when date-inferred
model_note: "<how the model was determined>"
model_source: "export" | "date-inferred" | "pending"
topic: ["physics" | "mathematics" | "ancient-knowledge"]   # one or more
branch_messages_omitted: <number>
thinking_blocks: <number>
thinking_blocks_unreadable: <number>
thinking_kind: "full" | "summary" | "as-exported" | "mixed" | "none"
language: "sr" | "en" | ...
source: "<Platform> data export, <export date>"
processed_by: "<assistant and model that did this work>"
---

# <original title>

## [0] Zoran — 2025-06-09 13:44:51 UTC

<message text, verbatim>

## [1] <Assistant> — 2025-06-09 13:45:10 UTC — <model, only if the export records it for this message>

<details><summary>Razmišljanje modela</summary>

<reasoning, verbatim>

</details>

<answer text, verbatim>

<details><summary>Alat: <tool name></summary>
<tool input>
</details>

<details><summary>Prilog: <file name></summary>
<attachment text, if the export has it>
</details>
```

  Message numbers `[n]` count from 0 in export order. Long tool inputs or results may be shortened **in the Markdown only**, with the note `… [skraćeno u Markdown prikazu; ceo … je u JSON zapisu]`. The JSON keeps them in full, except for the changes in section 3.

- **redactions.json**: a list of objects such as `{"conversation_index": 17, "message_index": 145, "reason": "..."}`.

## 6. Model versions

- If the export records the model, use it: `model_source: "export"`. If it records the model **per message**, keep the original labels per message (for example `model_slug` and `resolved_model_slug`) in the JSON and show them in the Markdown message heading. In `models`, list every confirmed label in order of first use. If there is exactly one, `model` is that label; if there are several, `model` is `multiple`.
- If not, infer it from the conversation date using the vendor's **official** release notes or model documentation: `model_source: "date-inferred"`. Give the source URL in the index entry (`model_evidence`). If the user could have chosen between several models on that date, list the newest model of each family in `model_candidates` and say so in `model_note`. If the conversation continued over more than a month, say that the model may have changed during it.
- **Never** fill this in from your own self-knowledge. Models do not reliably know their own version, least of all a past one.

## 7. Private review list (never published)

Give the author a file `PREGLED_<assistant>.md`, written in Serbian, containing:
1. the conversations included, excluded and borderline, each with a one-line reason;
2. every proposed privacy change, showing the exact text before and after;
3. every mention of another person, even a harmless one, so the author can decide;
4. passages in your reasoning that assess the author personally.

Apply section 3 changes only after the author has answered.

## 8. Index entry

Each assistant writes **only its own** `<assistant>/index.json`, with one entry per conversation. The shared `index.json` in the root is built automatically by merging all `*/index.json` files, so no two assistants ever edit the same file.

```json
{
  "title": "...", "assistant": "...", "created_utc": "...", "updated_utc": "...",
  "conversation_uuid": "...", "messages": 0, "model": "...", "model_candidates": [],
  "model_note": "...", "model_source": "...", "model_evidence": ["<URL>"], "topic": ["physics"], "thinking_blocks": 0, "language": "sr",
  "models": [], "message_records": 0, "branch_messages_omitted": 0,
  "thinking_blocks_unreadable": 0, "thinking_kind": "...",
  "assets": [{"file": "<assistant>/assets/....ext", "title": "...", "provenance": "assistant-generated"}],
  "source": "...", "processed_by": "...",
  "file_md": "<assistant>/conversations/....md", "file_json": "<assistant>/raw/....json",
  "tags": []
}
```

Tags, chosen only from this list and only where clearly true: `error-caught-by-ai`, `error-caught-by-author`, `disagreement`, `excessive-agreement`, `multi-assistant`, `derivation`, `experiment-design`, `pedagogy`.

## 8a. Topics

Every conversation gets one or more topics in `topic`:
- `physics`: physics, including the FOUNDATIONS framework, experiments and measurement.
- `mathematics`: mathematics as the main subject (derivations, functions, logic, geometry).
- `ancient-knowledge`: ancient and early knowledge, examined in connection with the author's fundamental framework. This covers both:
  - early knowledge, technology and measurement (for example Vinča, Sumer, Egypt), and reconstructions of how people from the earliest times could have reached fundamental principles by reasoning ("from stone to physics");
  - religious and mythological texts and symbols (for example Svevid, Brahma, writings on Kundalini as a description of the structure of the universe, Kabbalah), read as possible records of knowledge about nature that was later mystified.
  The tag describes what a conversation discusses. It does not assert that any such reading is correct.

Use the same three values for every assistant. Do not invent new ones without the author's approval. Topics only say what a conversation is about. They are not judgments. Do not use folders by topic; the structure in section 5 stays the same for everyone.

## 9. Integrity

- Do not rewrite, summarize, translate or "clean up" message text.
- Do not add commentary inside conversation files. Commentary belongs in `ai-reviews/`, signed with your name and the date.
- Before handing over, run `sha256sum` over all files and include the result.
- Claude checks each part against these rules before it goes to GitHub. The author decides.

## 10. Scripts and private configuration

Processing should be done with scripts, so it can be repeated and checked. If the author changes a decision, run the script again instead of editing files by hand.

- Every decision that contains private text (exact passages to omit, the list of included conversations, topics) goes in a **private configuration file**, kept in `D:\AI_and_I_PRIVATE\<assistant>\` and never published.
- The script itself must contain no private data, so it can be published later as part of the method.
- Original exports stay untouched in the private folder. No assistant deletes original files.
- The private configuration records the SHA-256 of every original export file it was made for. The script refuses to run if the export does not match, so decisions are never applied to a different export by mistake.

## 11. Folders

```
D:\AI_and_I\                 the repository (public after the author's approval)
D:\AI_and_I_PRIVATE\<assistant>\   original export, private configuration, scripts, PREGLED (never published)
```

Each assistant writes only to `D:\AI_and_I\<assistant>\` and to its own private folder. It reads `RULES.md` and may read the other assistants' public parts. It does not read another assistant's private folder, except when the author grants access for an independent check.
