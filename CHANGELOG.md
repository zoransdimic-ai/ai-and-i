# Changelog

All notable changes to this archive are listed here. Releases use [semantic versioning](https://semver.org/): a new assistant or a new batch of conversations is a minor release (1.1.0, 1.2.0 …), corrections to an existing part are a patch release (1.0.1 …). Each entry gives the date of publication; the dates of the underlying decisions are in `methodology/`.

---

## [1.1.0] — 2026-12-13

### Added

- **Gemini (Google):** 17 conversations, 584 messages, Aug 2025 – Jul 2026, from a Google Takeout export (Gemini Apps activity). Prepared by Claude, after a first inventory by Gemini CLI; checked twice by DeepSeek (DSH).
- Gemini entries in the shared `index.json` (now 130 entries) and in `checksums.sha256`.
- `methodology/`: decisions for the Gemini part and a Gemini column in the comparison of parts.
- `methodology/statements/SAGLASNOST_gemini.md`: Gemini's statement of consent to publication, as a participant.

### Notes

- The Gemini export has no conversation titles and no model names. Sixteen titles were supplied by the author from the Gemini app; one is the beginning of the first prompt. Models are inferred from dates.
- Gemini conversations from some periods are missing from the export (for example July 2025) although traces of them remain; they could not be published.

### Planned

Conversations with Qwen, Grok and Kimi, as later minor releases.

---

## [1.0.0] — 2026-12-12

### Added

- **ChatGPT (OpenAI):** 40 conversations, 1,099 messages, Feb 2023 – Nov 2026. Prepared by Codex and ChatGPT; checked by Work and Claude.
- **Claude (Anthropic):** 40 conversations, 1,542 messages, Jun 2025 – Oct 2026. Prepared by Claude; checked by DeepSeek.
- **DeepSeek:** 33 conversations, 610 messages, Feb 2025 – Sep 2026. Prepared by Claude; checked by DeepSeek, which also expressed its support for publication as a participant.
- `RULES.md` version 1.4, the shared rules for every part.
- `LICENSE`: CC BY 4.0, except third-party material listed in `chatgpt/attribution.json`.
- Shared `index.json` (113 entries), `checksums.sha256` and a `SHA256SUMS` manifest in each part.
- `methodology/`: decisions, selected original reports and the participants' statements.

### Known differences between parts

Described in `methodology/`: the formats of the redaction logs, how message numbers behave, where web-content markers appear (Markdown and JSON, or JSON only), and how model reasoning is handled. All parts follow `RULES.md` 1.4.

### Planned

Conversations with Gemini, Qwen, Grok and Kimi, as later minor releases.
