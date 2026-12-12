# PROVERA_DSH — nalazi provere arhive

*Proveru je 8. 12. 2026. uradio DeepSeek (DeepSeek Harness), čitanjem javnog dela repozitorijuma i privatnog izvoza. Provera je rađena bez izmena; izmene koje je autor odobrio posle provere navedene su u odeljku 3.3.*

## 0. Obim i metod

Provereni su `claude/` (40 razgovora), `chatgpt/` (40) i `deepseek/` (33) prema `RULES.md` 1.4. Korišćeno: front matter, Markdown, `raw/*.json`, `*/index.json`, `*/redactions.json`, `checksums.sha256`, originalni izvozi i privatni `PREGLED_*`. Provere su skriptovane: brojanje markera, poređenje numeracije sa izvozom (`export_index`), poređenje THINK fragmenata sa Markdownom, provera da uklonjeni tekst nije ostao u izvozu ni u raw-u.

## 1. Claude (40 razgovora)

### 1.1 Reasoning (§4) — neslaganje

- U 5 razgovora `thinking_blocks` u front matteru ne odgovara nijednom vidljivom bloku u Markdownu: `2026-08-05_eksport-razgovora-na-github` (224 prijavljeno / 105 vidljivo), `2026-08-10_lifschitz-kontinuum-i-zakon-energije-vremena` (5/0), `2026-10-11_konverzija-teksta-u-word-fajl` (43/0), `2026-10-26_foton-kao-soliton-i-snellov-zakon` (66/0), `2026-10-26_snellov-zakon-i-model-fotona` (1/0).
- U raw JSON-u ti blokovi postoje samo kao `signature` (66 = 66 u fotonu), dakle nečitljivi su. Po §4 treba ih brojati u `thinking_blocks_unreadable`, a tamo stoji 0.
- Ukupno: 632 prijavljena bloka, 398 vidljiva.

### 1.2 Redakcije (§3) — nedostaju zapisi za web

- Markeri: 106 `[izostavljeno…]`, 3 `[email autora]`, 54 `[sadržaj web stranica izostavljen…]`, 23 sistemska bloka memorije — oko 186 oznaka.
- `claude/redactions.json` ima 115 zapisa i nijedan sa razlogom „web“, iako u Markdownu postoji 54 uklanjanja teksta stranica. To je izmena bez evidencije (§3).
- `conversation_index` ide do 61 pri 40 objavljenih razgovora — numeracija izvoza, nigde definisana.

### 1.3 Numeracija (§2a) — u redu

- Brojevi su uzlazni; praznine se poklapaju sa `branch_messages_omitted` u svih 40 razgovora.

## 2. ChatGPT (40 razgovora)

### 2.1 Format (§5)

- Nijedan `<details>` blok u celom delu: nema prikaza razmišljanja, poziva alata ni priloga u propisanom obliku. Umesto toga:
  - 642 markera `[izostavljeno: razmišljanje bez potvrđene korisničke dostupnosti]`,
  - 216 markera `[prilog nije dostupan u originalnom izvozu]`.
- Oba teksta su van tabele markera u §3, a reasoning se pojavljuje kao **zasebne poruke**, a ne unutar odgovora kome pripada.

### 2.2 Numeracija (§2a)

- U 37 od 40 razgovora brojevi nisu uzlazni; npr. `2025-08-13_gravitaciono-skretanje-fotona.md`: `[151]`, `[253]`, `[107]`, `[113]`. Brojevi su permutacija opsega iz izvoza, pa se iz njih ne vidi gde su grane izostavljene, suprotno §2a.
- Zaglavlja koriste ISO vreme (`2025-08-13T09:25:40.477000Z`), a claude/deepseek `2025-08-13 09:25:40 UTC`.

### 2.3 Redakcije (§3)

- 2884 zapisa: web 1900, history 79, memory 25, person 3, family 5, reasoning_withheld 642, attachment_unavailable 216, side_branches 8, external_illustration_rights 5, secret 1.
- U Markdownu se vidi 651 marker (`[izostavljeno…]`, od toga 642 reasoning) i 216 za priloge; za 1900 web, 79 history i 25 memory zapisa nema markera u Markdownu jer se tool pozivi uopšte ne prikazuju.
- U raw JSON-u markeri za web postoje (1900 `snippet` polja zamenjeno), pa izmene nisu nevidljive u zapisu, ali su nevidljive u čitljivom tekstu.
- `conversation_index` ide do 90 pri 40 objavljenih razgovora; šema se razlikuje od claude/deepseek (`occurrences`, `field_ordinals`, engleski kodovi razloga).

## 3. DeepSeek (33 razgovora) — provera 8. 12. 2026.

### 3.1 §2a — u redu

- Brojevi poruka su tačno `export_index` iz izvoza u svih 33 razgovora; numeracija uzlazna; praznine = `branch_messages_omitted` (ukupno 106 izostavljenih poruka u 5 razgovora: 25, 60, 2, 5, 14).

### 3.2 §4 — u redu

- 257 blokova razmišljanja: broj `THINK` fragmenata u raw-u = front matter = vidljivi `<details>` blokovi (0 neslaganja), tekst doslovan (provereno na uzorku).
- 31 razgovor `full`, 2 razgovora `none` (tamo reasoning nije bio uključen); `thinking_blocks_unreadable` svuda 0 i to je tačno.

### 3.3 §3 — izvršenje u redu; odluke zabeležene

- Web: 30 uklanjanja teksta stranica = 30 markera u Markdownu = 30 u raw-u = 30 zapisa u `redactions.json`; u izvozu tačno 30 nepraznih `snippet` polja; posle izmene nijedan `snippet` nije ostao. Naslovi, adrese i upiti sačuvani.
- Privatnost: 1 izmena (poruka 149), marker na pravom mestu u Markdownu i raw-u, original je u izvozu postojao, u objavljenom delu ga nema; zapisano `replaced_chars: 78`, `approval: individual`.
- Nema mejlova, telefona ni podataka naloga. Jedina IP-adresa je javni URL Enciklopedije Stanford, što §3 dozvoljava.

**Odluke (8. 12. 2026):**

1. **Odobrenje (P1).** Autor je potvrdio da je odobrenje za izmenu u poruci 149 dato usmeno, nakon čitanja `PREGLED` fajla. Zapis u `redactions.json` dopunjen je poljima `conversation_uuid` i `note` sa tom potvrdom.
2. **P2 (pomen akademika i unuke).** Odlučeno je da se pomen zadrži: unuka je javna ličnost (poznata fizičarka) i podatak je već javno dostupan u intervjuu u „Galaksiji“. Izmena nije potrebna.
3. **`conversation_index`.** Problem je priznat i biće rešen dodavanjem `conversation_uuid` u `redactions.json`, počev od zapisa za poruku 149; ostale zapise treba dopuniti na isti način.

**Sitnije, ostaje da se sredi:**

- Web zapisi nemaju broj uklonjenih znakova (samo `approval`), pa §3 „how many characters or occurrences“ nije ispunjen za njih.
- Raw JSON dobija polje `note` koga izvoz nema (pragmatično, ali je dodatak šemi).
- Rečenica o granama je gramatički neujednačena („2 poruka … je izostavljeno“).
- Pismo o ovom delu kaže „34 zapisa“ za web, a stvarno je 30 uklanjanja.

## 4. Zajedničko (root)

- `index.json`: 113 unosa (40 + 40 + 33), bez duplikata UUID; svi putevi postoje.
- `checksums.sha256`: 271/271 otisaka se poklapalo pre izmene `deepseek/redactions.json`; posle izmene taj otisak više ne važi i kontrolne sume treba ponovo generisati.
- Imena fajlova: ASCII, ≤60 znakova, datum u imenu = `created_utc` (sva 113).
- Asseti: 32, svi linkovani iz Markdowna, svi sa provenijencijom.
- `tags` su prazni u svih 113 unosa (dozvoljeno, ali vredi potvrditi da nije propust).
- Nedostaju `gemini/`, `grok/`, `kimi/`, `qwen/` i `ai-reviews/` (README ga najavljuje).
- `chatgpt/SHA256SUMS` postoji kao dodatni, neopisan fajl pored root otisaka.

## 5. Predlozi

1. Claude: prebrojati nečitljive blokove u `thinking_blocks_unreadable` (5 fajlova, 234 bloka) ili ih prikazati; dodati web zapise u `redactions.json` (54).
2. ChatGPT: prenumerisati poruke u redosledu izvoza, prikazati reasoning i tool pozive u `<details>`, zameniti dva nestandardna markera propisanim oblicima.
3. Svuda: definisati `conversation_index` (izvoz ili objavljeni skup) i/ili dodati `conversation_uuid` u `redactions.json`; ujednačiti šemu zapisa.
4. DeepSeek: odluke iz 3.3 su potvrđene; dopuniti `conversation_uuid` u ostalim zapisima, dodati broj uklonjenih znakova za web i ispraviti „34“ na „30“ u pismu i `PREGLED`-u.
