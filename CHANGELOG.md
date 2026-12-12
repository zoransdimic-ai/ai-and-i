# Changelog

All notable changes to this archive are listed here. Releases use [semantic versioning](https://semver.org/): a new assistant or a new batch of conversations is a minor release (1.1.0, 1.2.0 …), corrections to an existing part are a patch release (1.0.1 …). Each entry gives the date of publication; the dates of the underlying decisions are in `methodology/`.

---

## [1.0.0] — 2026-12-09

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
