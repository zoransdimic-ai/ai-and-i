---
title: "Crveni pomak u CMB"
assistant: "ChatGPT (OpenAI)"
created_utc: "2025-10-22T12:18:16.717354Z"
updated_utc: "2025-10-22T12:34:01.764967Z"
conversation_uuid: "68f8cb31-e830-8327-ade4-eb08c0ba6a45"
messages: 8
message_records: 11
model: "multiple"
models: ["gpt-5", "gpt-5-thinking"]
model_source: "export"
model_note: "Oznake zabeležene u izvozu."
topic: ["physics"]
branch_messages_omitted: 0
thinking_blocks: 0
thinking_blocks_unreadable: 3
thinking_kind: "none"
language: "sr"
source: "ChatGPT data export, 2026-11-30"
processed_by: "Codex (OpenAI)"
---

# Crveni pomak u CMB

## [10] Zoran — 2025-10-22T12:18:16.297000Z

1) Da li je registrovan, i kako, crveni pomak u kosmičkom pozadinskom zračenju (CMB)?
2) Gde se "na mapi" CMB zračenja nalaze kvazari?

## [2] ChatGPT (OpenAI) — 2025-10-22T12:18:16.576767Z — gpt-5

Odlično pitanje — ono zapravo zadire direktno u fundamentalnu kosmologiju.  
Odgovor ću podeliti u dva dela, jer su tvoje tačke (1) i (2) fizički i konceptualno različite.

---

## 1. Crveni pomak u kosmičkom pozadinskom zračenju (CMB)

image_group{"layout":"carousel","aspect_ratio":"16:9","query":["CMB power spectrum plot","CMB blackbody spectrum COBE FIRAS","CMB dipole anisotropy map WMAP","CMB temperature map Planck"]}

### 📡 Da li je zabeležen crveni pomak?  
Da — **da nije bilo crvenog pomaka, CMB ne bi bio na mikrotalasnim talasnim dužinama**.  
Kada je ovo zračenje emitovano (oko 380.000 godina nakon Velikog praska, tokom **rekombinacije**), temperatura svemira bila je približno 3000 K — odgovarajuća talasna dužina zračenja bila je u **vidljivom i bliskom infracrvenom spektru**.  

Tokom narednih 13,8 milijardi godina prostor se širio, a **talasne dužine tog zračenja su se proporcionalno rastezale**. Danas odgovaraju temperaturi od oko 2,725 K i nalaze se u **mikrotalasnom domenu (oko 1,9 mm talasne dužine)**.

### 🧮 Veličina crvenog pomaka
Ovaj efekat se izražava kao kosmološki crveni pomak:  
\[
1+z = \frac{\lambda_{\text{danas}}}{\lambda_{\text{emitovano}}} \approx \frac{3000\ \text{K}}{2,725\ \text{K}} \approx 1100
\]
dakle
\[
z \approx 1090.
\]
To je najveći opaženi kosmološki crveni pomak — i predstavlja **“površinu poslednjeg raspršenja”**.

### 📈 Kako je to registrovano eksperimentalno  
- Sateliti kao što su entity["spacecraft", "COBE"], entity["spacecraft", "WMAP"] i entity["spacecraft", "Planck"] izmerili su spektar CMB sa visokom preciznošću.  
- Taj spektar savršeno odgovara **crnom telu sa T ≈ 2,725 K**, što je upravo rezultat kosmološkog crvenog pomaka od ~1100.

👉 Dakle: **sam CMB je “dokaz crvenog pomaka”** — to je svetlost koja je “pocrvenela” od vidljive do mikrotalasne zbog širenja prostora.

---

## 2. Gde se kvazari nalaze na mapi CMB?

image_group{"layout":"carousel","aspect_ratio":"16:9","query":["Planck CMB full-sky map","WMAP ILC CMB map","CMB foreground mask point sources","quasar distribution sky map"]}

### 🌀 Kvazari su mnogo bliži od “površine poslednjeg raspršenja”  
- Kvazari su **aktivna jezgra galaksija**, na crvenim pomacima tipično od \( z \sim 0,1 \) do \( z \sim 7 \).  
- Površina poslednjeg raspršenja (CMB) je na \( z \sim 1100 \).  
- Dakle, kvazari su **“ispred” CMB zračenja**, u vremenu koje dolazi mnogo kasnije nakon rekombinacije.

### 🧭 Na CMB mapama
- Mapa CMB pokazuje **pozadinsko zračenje iz celog neba** — projekcijom na sferu.  
- Kvazari se na takvim mapama ne vide direktno jer ne emituju značajno u mikrotalasnom CMB opsegu.  
- Međutim, **njihova lokacija na nebu može se preklopiti sa CMB mapom**, jer i CMB i kvazari dolaze iz tačno određenih uglovnih koordinata.

👉 U praksi:
- Astronomi prave **“cross-correlation” mape** — porede raspodelu kvazara i male fluktuacije u CMB-u.  
- Takve korelacije se koriste za istraživanje **efekta kasne integrisane Sachs-Wolfe korekcije** i **Sunyaev–Zeldovich efekta**: kvazari i galaktički klasteri mogu **blago izobličiti CMB signal** prolaskom CMB fotona kroz njihova gravitaciona i toplotna polja.

### 📌 Zaključak:
- Kvazari **postoje u prostornom prednjem planu** CMB-a.  
- Na “mapi CMB” (kao što su Planck ili WMAP slike), **njihove pozicije bi bile tačkaste oznake preko mape pozadine**, ako se obeleže.  
- Ali **oni nisu deo CMB**, već izvor dodatnih efekata (gravitaciono sočivo, Sunyaev–Zeldovich efekat, Sachs-Wolfe korelacija).

---

## 📚 Sažetak

| Tema                             | CMB                                     | Kvazari                                                  |
|------------------------------------|------------------------------------------|----------------------------------------------------------|
| Crveni pomak                       | Da, z ≈ 1090                             | Tipično z = 0.1–7                                        |
| Udaljenost / epoha                 | Rekombinacija (380.000 god. posle početka) | Mnogo kasnije u istoriji svemira                        |
| Na mapi CMB                        | Pozadina celog neba                      | Tačkaste lokacije preko pozadine                        |
| Emisija                            | Mikrotalasna (T ≈ 2,725 K)               | Radio, optička, X i γ (vrlo energična)                   |
| Odnos                              | CMB = “iza”, kvazari = “ispred”          | Kvazari mogu uticati na CMB kroz SZ i ISW efekte         |

---

Ako želiš, mogu ti pokazati **primer stvarne Planck mape** sa **superponovanom pozicijom poznatih kvazara** (npr. iz SDSS kataloga), kako bi se videlo kako “stoje” na pozadini CMB-a.  
Želiš li da napravim takav vizuelni primer? 📡🌀

## [6] Zoran — 2025-10-22T12:24:14.735000Z

Koji vremenski period je bio potreban da bi se detektovao crveni pomak u zračenju koje dolazi sa kvazara?

## [8] ChatGPT (OpenAI) — 2025-10-22T12:24:17.689335Z — gpt-5-thinking

[izostavljeno: razmišljanje bez potvrđene korisničke dostupnosti]

## [4] ChatGPT (OpenAI) — 2025-10-22T12:24:50.083062Z — gpt-5-thinking

[izostavljeno: razmišljanje bez potvrđene korisničke dostupnosti]

## [0] ChatGPT (OpenAI) — 2025-10-22T12:24:50.405049Z — gpt-5-thinking

[izostavljeno: razmišljanje bez potvrđene korisničke dostupnosti]

## [3] ChatGPT (OpenAI) — 2025-10-22T12:24:50.327145Z — gpt-5-thinking

Kratko: “vremenski period” može značiti tri različite stvari, pa ću odgovoriti na sve tri — to je najčešća zabuna.

1) Koliko je vremena svetlosti “trebalo” do nas (kosmološki pogled-unazad)?  
Crveni pomak kvazara je posledica širenja svemira tokom puta fotona do nas. Za kvazare tipičnih crvenih pomaka:
- z ≈ 1 → svetlost nam stiže posle ~8 milijardi godina,
- z ≈ 6 → posle ~12–13 milijardi godina.  
Ovo je tzv. look-back time: “starost” fotona koje danas merimo, definisana kosmološkim parametrima. citeturn0search8

2) Koliko vremena je potrebno da GA DETEKTUJEMO u praksi (posmatrački “ekspozicioni” vremenski raspon)?  
Sam crveni pomak meri se iz spektra kvazara (prepoznavanjem linija kao što su Lyman-α, C IV, Mg II) i to se postiže jednim ili više spektroskopskih snimaka — tipično od **minuta do nekoliko sati integracije** zavisno od teleskopa i sjaja objekta. Primeri iz prakse idu od desetina minutnih ekspozicija (sklopljenih/“stacked”) do stotina minuta na velikim teleskopima; veliki arhivi (npr. UVES/VLT) sabiraju i na hiljade sati preko mnogih objekata. citeturn0search6turn0search5turn0search26turn0search10

3) Koliko dugo treba da bismo uopšte primetili PROMENU crvenog pomaka (tzv. “redshift drift”/Sandage–Loeb test)?  
To je sasvim drugo pitanje: kosmičko ubrzanje menja crveni pomak kvazara **neznatno** kroz vreme (reda centimetara u sekundi na deceniju). Realna detekcija tog mikroskopskog pomeraja zahteva **decenije praćenja** i ogromno vreme integracije na next-gen teleskopima (ELT), reda hiljada sati tokom ~50 godina. citeturn0search9turn0search15turn0search20

Napomena (istorijski kontekst): prvi “prepoznati” crveni pomak kvazara dobijen je 1963. kada je Maarten Schmidt identifikovao Balmerove linije u 3C 273 (z=0,158) — ključ je bio upravo spektroskopsko prepoznavanje linija, a ne dugotrajno čekanje da se crveni pomak “nakuplja”. citeturn0search0turn0search2turn0search12

Znači:  
- kosmološko “trajanje” puta fotona je milijarde godina (zavisi od z),  
- posmatrački da izmerimo z: minuti–sati po objektu,  
- da uočimo promenu z kroz vreme: decenije + najmoćniji spektrografi.

## [9] Zoran — 2025-10-22T12:29:31.714000Z

Rekao si "Napomena (istorijski kontekst): prvi “prepoznati” crveni pomak kvazara dobijen je 1963. kada je Maarten Schmidt identifikovao Balmerove linije u 3C 273 (z=0,158) — ključ je bio upravo spektroskopsko prepoznavanje linija, a ne dugotrajno čekanje da se crveni pomak “nakuplja”.
Sa čime su upoređene te spektralne linije? Sa nekim ranijim merenjem zračenja koje dolazi sa tog kvazara?

## [1] ChatGPT (OpenAI) — 2025-10-22T12:29:32.133490Z — gpt-5

Odlično pitanje — to je zapravo **ključni trenutak** u istoriji kosmologije i astrofizike.  
Odgovor je: **nije bilo ranijih merenja zračenja sa tog kvazara**. Crveni pomak nije izmeren “u odnosu na neki njegov raniji spektar”, nego u odnosu na **poznate laboratorijske talasne dužine** spektralnih linija koje su već bile detaljno izmerene na Zemlji.

Evo kako je to tačno izgledalo:

---

## 🧪 1. Šta je Schmidt uradio 1963.

image_group{"layout":"carousel","query":["3C 273 quasar optical spectrum","Maarten Schmidt 1963 quasar discovery","Lyman alpha emission line spectrum illustration","Balmer series hydrogen lines diagram"]}

- Kvazar entity["astronomical_object", "3C 273"] je najpre identifikovan kao neobično svetao radio-izvor.  
- Spektar njegovog optičkog zračenja prikazan je u formi linija koje nisu “odmah” odgovarale nijednom poznatom obrascu iz galaksija ili zvezda.  
- **Maarten Schmidt** je uporedio položaje tih linija sa poznatim spektralnim linijama **vodonika** (posebno Balmerove serije: Hα, Hβ, Hγ…) u laboratorijskim uslovima.  
- Kada je izračunao pomeraj talasnih dužina, ustanovio je da su **sve linije konzistentno pomerene ka crvenom delu spektra** — i to odgovara crvenom pomaku \( z = 0.158 \).

👉 Dakle:
\[
\lambda_{\text{posmatrano}} = (1+z)\,\lambda_{\text{laboratorijsko}}
\]
gde su \(\lambda_{\text{laboratorijsko}}\) vrednosti iz atomske fizike (poznate decenijama ranije).

---

## 🧭 2. Referentna tačka bila je **standardni atomski spektar**, a ne kvazar

- Astronomi imaju vrlo precizne tablice spektralnih linija za mnoge elemente, naročito vodonik.  
- Te linije služe kao “merna letva” (standard).
- Kada se linije iz spektra udaljenog objekta ne poklapaju direktno, ali se sve nalaze u tačno istom relativnom odnosu, izračunavanjem z se dobija **crveni pomak**.

To znači:
- nije bilo potrebno nikakvo “prethodno merenje” tog kvazara,
- crveni pomak je **zaključen iz jedne spektroskopske posmatračke kampanje**.

---

## 📡 3. Zašto je ovo bilo toliko značajno

Do tada:
- crveni pomaci su bili poznati kod galaksija (od vremena entity["people", "Edwin Hubble"] — kraj 1920-ih),
- ali kvazari su imali mnogo **veći pomak** i **vrlo jaku svetlost**, što je ukazivalo da potiču sa ogromnih udaljenosti.

Otkriće iz 1963. — da se spektar kvazara poklapa sa spektrom vodonika, ali pomerenim — bio je **prvi dokaz da kvazari nisu “nepoznate čestice”** već **udaljeni kosmički objekti** sa velikim crvenim pomakom.

---

## 📚 Sažetak

| Element                         | Opis                                                                                   |
|----------------------------------|------------------------------------------------------------------------------------------|
| Šta je mereno                    | Spektralne linije u optičkom spektru kvazara 3C 273                                      |
| Sa čime je upoređeno             | Standardni laboratorijski spektar vodonika (Balmerove linije)                            |
| Rezultat                         | z = 0,158 (značajan crveni pomak)                                                       |
| Zaključak                        | Kvazar je veoma udaljen izvor — crveni pomak posledica širenja prostora, ne lokalnog efekta |
| Nije bilo                        | prethodnih merenja samog kvazara                                                        |

---

Ako želiš, mogu ti pokazati **grafički prikaz preklapanja laboratorijskog spektra i spektra kvazara 3C 273**, baš onako kako ga je Schmidt identifikovao 1963. — želiš li da napravim takav dijagram? 📈✨

## [5] Zoran — 2025-10-22T12:33:31.724000Z

Šta se podrazumeva pod tzv. "hlađenjem" fotona (prilikom formiranja Einstein-Bose kondenzata)?

## [7] ChatGPT (OpenAI) — 2025-10-22T12:33:32.045977Z — gpt-5

Odlično pitanje — to što se u literaturi naziva **„hlađenje fotona“** u kontekstu formiranja entity["scientific_concept", "Bose–Einsteinov kondenzat"] (BEC) fotona **nije** “klasično” hlađenje u smislu smanjenja njihove brzine (jer fotoni uvek putuju brzinom \( c \) u vakuumu).  
Radi se o **smanjenju njihove efektivne energije i “temperaturne raspodele” sistema fotona** kroz interakciju sa materijalom i okolinom.

Da razložimo ovo jasno:

---

## 1. Klasičan problem: zašto se fotoni „ne mogu ohladiti“ u vakuumu

image_group{"layout":"carousel","query":["Bose Einstein condensate photons illustration","photon BEC microcavity diagram","photon gas energy distribution illustration","BEC photonic condensation artwork"]}

- Fotoni nemaju masu mirovanja i **uvek** imaju brzinu \( c \) — ne možemo ih „usporiti“.  
- Ako sistem fotona „hladimo“ u vakuumu (smanjujemo temperaturu), fotoni jednostavno nestaju — oni se apsorbuju u zidovima posude, jer broj fotona **nije konzervisan**.  
- Zato običnim snižavanjem temperature ne možemo postići fotonski BEC.

---

## 2. Kako se zaista postiže „hlađenje fotona“

Prvi eksperimentalni fotonski BEC je ostvaren 2010. u eksperimentima entity["organization", "Universität Bonn"] (tim Martina Weitz-a).  
Ključ je bio u tome da se **fotoni „zarobe“ u rezonantnu optičku šupljinu** između dva vrlo reflektujuća ogledala ispunjenu bojom (fluorescentnim molekulima):

- Fotoni se **više puta reflektuju** između ogledala i **interaguju sa molekulima boje**.  
- Molekuli **apsorbuju i reemituju** fotone.  
- Tokom ovih procesa dolazi do **termodinamičke razmene energije** — fotoni dobijaju raspodelu energije u skladu sa temperaturom molekula.  
- Na taj način se uspostavlja **ravnotežna temperaturna raspodela fotona**, iako se oni sami “ne hlade” kao čestice sa masom.

👉 Ovo se u literaturi naziva *thermalization of photons* (termodinamičko „hlađenje“).

---

## 3. Efektivna masa i kondenzacija

- U šupljini sa zakrivljenim ogledalima, frekvencija fotona zavisi od radijalnog kvantnog broja — ponašaju se kao da imaju **efektivnu masu**:
  \[
  m_{\text{eff}} = \frac{\hbar \omega_{\text{cutoff}}}{c^2}
  \]
- Kada se raspodela energija dovoljno “ohladi” (tj. fotoni pređu u osnovni mod), **veliki broj fotona zauzme istu kvantnu osnovnu energetsku stanje** — to je Bose–Einsteinova kondenzacija.

---

## 4. Dakle, pod „hlađenjem“ fotona se podrazumeva:

| Klasični smisao „hlađenja“           | Šta se zapravo dešava kod fotona                                 |
|---------------------------------------|--------------------------------------------------------------------|
| Smanjuje se brzina čestica           | Kod fotona — ne menja se brzina, već se redistribuiše energija     |
| Termička energija → manja            | Broj fotona se prilagođava temperaturi medijuma                    |
| Uspostavlja se niska T               | Temperatura fotonskog gasa prati temperaturu molekula boje         |
| Kondenzacija                        | Fotoni ulaze u osnovno kvantno stanje, kao i atomi kod BEC         |

---

## 5. Važan detalj

Za razliku od atomskog BEC:
- kod fotonskog BEC **nije potrebna ekstremno niska temperatura blizu apsolutne nule**;  
- eksperiment u Bonu je rađen na **sobnoj temperaturi**, jer fotoni brzo postižu termičku ravnotežu sa bojom.

---

## 📚 Zaključak

- “Hlađenje fotona” **ne znači** usporavanje svetlosti, već termalizaciju fotonske energije kroz višestruko apsorbovanje i reemitovanje u zatvorenom sistemu.  
- Ovo omogućava da se fotoni ponašaju kao gas sa efektivnom masom i temperaturom, koji može kondenzovati u BEC stanje.  
- Fenomen je **termodinamičke prirode**, a ne klasično mehaničke.

---

Ako želiš, mogu ti korak po korak prikazati **matematički opis efektivne mase fotona u rezonantnoj šupljini i uslova za fotonski BEC** — želiš li da uradimo i taj deo? 📐✨

