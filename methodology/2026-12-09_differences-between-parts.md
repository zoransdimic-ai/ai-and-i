# Differences between the parts of release v1.0.0

*Compiled by Claude (Anthropic, Opus 5.5) on 9 December 2026. All three parts follow `RULES.md` 1.4. The differences below come from differences between the assistants' exports and from who prepared each part.*

| | ChatGPT | Claude | DeepSeek |
|---|---|---|---|
| Prepared by | Codex and ChatGPT (OpenAI) | Claude (Anthropic) | Claude (Anthropic) |
| Checked by | Work, Claude | DeepSeek | DeepSeek |
| Conversations | 40 of 95 in the export | 40 of 65 | 33 of 37 |
| Main branch taken from | `current_node` in the export | last message in the export | `current_message_id` in the export |
| Model | recorded in the export, per message (`model_source: export`) | not recorded; newest Opus and Sonnet on the start date (`date-inferred`) | not recorded; inferred from the date and from whether reasoning was switched on (`date-inferred`) |
| Readable reasoning | not published; 642 records replaced by a marker (visibility to the user not confirmed) | published, 398 blocks; 234 blocks have no text in the export (`thinking_blocks_unreadable`) | published in full, 257 blocks |
| Web search results | the selected main branches contain no separate tool-call or tool-result records; search results and references are stored in assistant-message metadata, and their redactions are marked in the JSON records and documented in the log | page text removed; marker in Markdown and JSON; log entry | page text removed; marker in Markdown and JSON; log entry |
| Attachments | 25 published; 216 references to files not in the export are marked | 4 assets created in the conversations | 3 images uploaded by the author; 19 document names only (no content in the export) |
| Third-party material | listed in `chatgpt/attribution.json`, excluded from the repository licence | none listed | none listed |

## Message numbers

All parts number messages in the order of the records in the export, before side branches are removed (`RULES.md` §5).

- **Claude and DeepSeek:** the export order is chronological, so numbers rise through each conversation and gaps show where side branches were.
- **ChatGPT:** the export stores messages as a tree whose record order is not always chronological. The Markdown follows the conversation from start to end, so numbers can jump backwards and forwards. They still identify each record in the export exactly.

## Redaction logs (`redactions.json`)

Every entry has `conversation_uuid` and none contains removed text. The formats differ:

- **ChatGPT:** detailed locators (`field_ordinals`, `field_offset`), English reason codes (`web`, `history`, `memory`, `family`, `person`, `secret`, `reasoning_withheld`, `attachment_unavailable`, `side_branches`, `external_illustration_rights`), type of approval, and decision identifiers such as `P-039`.
- **Claude and DeepSeek:** conversation and message number, reason, size of the change, and type of approval where it applies.

`conversation_index` is the conversation's position in its own export as numbered by the script that prepared the part, not a position in this repository. In the Claude and DeepSeek parts it is the position after sorting the export by creation date, counted from 0. `conversation_uuid` is the reliable identifier.

## Serbian values in indexes and logs

| Value | Meaning |
|---|---|
| `nije zabeležen u izvozu` | not recorded in the export |
| `privatnost drugih osoba` | privacy of other people |
| `sporedne grane razgovora izostavljene (zadržana glavna grana)` | side branches omitted (main branch kept) |
| `sistemski blok memorije` | system-inserted memory block |
| `email autora` | the author's email address |
| `podaci naloga u prilogu …` | account data in an attachment |
| `rezultat pretrage razgovora/memorije ili izlaz sa neobjavljenim razgovorima` | result of a search of past conversations or memory, or tool output containing unpublished conversations |
| `isti privatni pasus citiran na drugom mestu (npr. u izlazu alata)` | the same private passage quoted elsewhere (for example in tool output) |
| `Razmišljanje modela` | model reasoning |
| `Prilog` | attachment |
| `Datoteka priložena u originalu (nije deo izvoza)` | file attached in the original conversation (not part of the export) |

Markers in the conversation text:

| Marker | Meaning |
|---|---|
| `[izostavljeno po želji autora: lični podaci koji se tiču drugih osoba]` | omitted at the author's request: personal details concerning other people |
| `[izostavljeno po želji autora: pomen druge osobe]` | omitted at the author's request: mention of another person |
| `[izostavljeno po želji autora: podatak koji otkriva identitet druge osobe]` | omitted at the author's request: detail identifying another person |
| `[email autora]` | the author's email address |
| `[izostavljeno: podaci korisničkog naloga]` | omitted: account data |
| `[izostavljeno: sistemski umetnut blok (memorija naloga)]` | omitted: system-inserted block (account memory) |
| `[izostavljeno: rezultat pretrage prethodnih razgovora ili memorije; …]` | omitted: result of a search of earlier conversations or memory |
| `[izostavljeno: izlaz alata sadrži sadržaj drugih, neobjavljenih razgovora]` | omitted: tool output contains other, unpublished conversations |
| `[sadržaj web stranica izostavljen (autorska prava); upit i adrese su sačuvani]` | web page content omitted (copyright); query and addresses kept |
| `[izostavljeno: poverljiv podatak]` | omitted: confidential data |
| `[izostavljeno: razmišljanje bez potvrđene korisničke dostupnosti]` | omitted: reasoning whose visibility to the user was not confirmed |
| `[prilog nije dostupan u originalnom izvozu]` | attachment not available in the original export |

## Other

- `processed_by` in the ChatGPT part names Codex without a model version; the ChatGPT part was not regenerated only to add it.
- In three DeepSeek conversations (translations and pasted English text with Serbian replies) the language was set to Serbian by hand.
