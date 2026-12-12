# Emisija gravitacionih talasa u ε–μ kontinuumu: skalarni sektor, tenzorsko proširenje i otvoreni dinamički problemi

**Projekat:** Osnovi postojanja (Foundations of Existence)
**Autor:** Zoran S. Dimić (izvođenje razvijeno u dijalogu sa AI asistentima)
**Datum:** septembar 2026.
**Verzija:** v2.1 — revidirano nakon dve nezavisne spoljne recenzije (vidi §0.2)

**Status:** Radni dokument. Multiple-logika, ugaoni identiteti i *dokaz egzistencije* (postoje parametri kontinuuma za koje tenzorski model reprodukuje GR amplitudu talasnog oblika i zračenu snagu) su solidni. Dva centralna dinamička pitanja — (i) šta redukuje pet bez-trag komponenti na dve propagirajuće polarizacije, i (ii) kakvo je kauzalno dinamičko upotpunjenje kompresionog konstrainta — su eksplicitno **otvorena** i oštro formulisana.

---

## 0. Obim i izjava o iskrenosti

### 0.1 Epistemičke etikete

Ovaj dokument tretira emisiju gravitacionih talasa (GW) u okviru $\{dt, 3D, \epsilon, \mu\}$ kontinuuma. Kroz ceo tekst koriste se eksplicitno označeni nivoi epistemičkog statusa:

* **[IZVEDENO]** — sledi iz postojećih aksioma/relacija okvira bez novog ulaza;
* **[ULAZ]** — novi dinamički sastojak, otvoreno naveden;
* **[OTVORENO]** — nerešeno pitanje, sa konkretnim predlogom za rešenje;
* **[HIPOTEZA]** — konzistentna mogućnost, fizički motivisana ali ne izvedena.

### 0.2 Istorija revizija (namerno ostavljena vidljivom)

* **v0 (ranija sesija):** tvrdnja $P_{skalar} = 2{,}5\,P_{GR}$. Pogrešno: amplituda ubacena ručno, nekonzistentni stepeni $c$, bez ugaonog proseka.
* **v1 (prva verzija ovog dokumenta):** tvrdnja $P_{skalar} = P_{GR}/24\pi$. Pogrešno: izvor u skalarnoj talasnoj jednačini propuštao faktor $4\pi$ (i znak) Poasonove jednačine, pa je i sama "statička provera" bila neispravna. Takođe: aritmetička greška faktora 2 u tenzorskom fluksu (jedn. 2.7–2.8); TT redukcija prikazana kao izvedena iako nije bila; parametri $C, g$ prikazani bliže predviđanjima nego što jesu; §3.5 prikazivao hipotezu kao razrešenje.
* **v2 (prva potpuna revizija):** sve navedeno ispravljeno. Zapažanja: konačne vrednosti $C = c^4/64\pi G$ i $g = 1/2$ **preživele** su ispravku aritmetike iz v1 nepromenjene.
* **v2.1 (druga runda recenzije):** ispravljen znak retardiranog multipola u §3.5 (zaostao iz ispravke §1.2); izvor u §2.3 ispravljen sa celog $T_{ij}$ na njegov bez-trag deo $T^{TF}_{ij}$ (konzistentnost traga od $\mathring\chi_{ij}$ — ovo *poboljšava* konstrukciju razdvajajući kompresiju od smicanja već na nivou izvora); ispravljen znak tenzorskog retardiranog rešenja u (2.2); precizirano da $A$ određuje energetsku normalizaciju moda, a ne njegovu brzinu (simetrični kinetički oblik u (1.0) ima $v=c$ za svako nenulto $A$); (2.9) preimenovano iz "opservacionog podatka" u uslov poklapanja normalizacije sa GR, u iščekivanju izvoda odziva detektora iz §2.7.

Tačan skalarni rezultat je $P_{skalar} = (A/F_{max})\cdot(2\pi/3)\,P_{GR}$, gde $A$ — kinetička normalizacija kompresionog polja — **nije fiksirana statikom** (§1). Uz kanonski izbor $A = F_{max}$ skalarni sektor pre-zrači $2\pi/3 \approx 2{,}09$ puta i isključen je binarnim pulsarima; uz kompresiju kao konstraint koji ne propagira, ne zrači ništa i model opstaje (§3). Skalarni sektor dakle *uči*, a ne *preti*: identifikuje koju dinamičku pretpostavku okvir mora da načini.

---

## 1. Skalarni (kompresioni) sektor

### 1.1 Lagranžijan sa pošteno prikazanom slobodom [HIPOTEZA za dinamiku]

Izotropnom kompresionom polju $\Psi(\vec x,t)$ (bezdimenziono; statika zahteva $\Psi = +GM/c^2r$ i $V_{ee} = c\,e^{-\Psi}$) se probno pridružuje najjednostavnija talasna dinamika:

$$L_\Psi = \frac{A}{2}\left[\frac{1}{c^2}\dot\Psi^2 - (\nabla\Psi)^2\right] - B\,\rho c^2 \Psi, \tag{1.0}$$

sa kinetičkom normalizacijom $A$ i spregom $B$. Euler–Lagrange:

$$\Box\Psi = -\frac{B}{A}\rho c^2, \qquad \Box \equiv \frac{1}{c^2}\partial_t^2 - \nabla^2. \tag{1.1}$$

**Statički limes [IZVEDENO, i fiksira samo jedan odnos]:** statika daje $\nabla^2\Psi = (B/A)\rho c^2$. Korišćenjem $\nabla^2(1/r) = -4\pi\delta^{(3)}(\vec r)$, rešenje je

$$\Psi = -\frac{B c^2}{4\pi A}\int\frac{\rho}{R}\,d^3x'.$$

Poklapanje sa statičkim rezultatom okvira $\Psi = +GM/c^2r$ zahteva

$$\frac{B}{A} = -\frac{4\pi G}{c^4} = -\frac{4\pi}{F_{max}}. \tag{1.2}$$

**Statikom je fiksiran samo odnos $B/A$.** Kinetička normalizacija $A$ — tj. energetska normalizacija (krutost) hipotetičkog propagirajućeg kompresionog moda — nije određena nijednim statičkim razmatranjem. (Napomena: $A$ *ne* određuje brzinu prostiranja: uz simetrični kinetički oblik iz (1.0) brzina talasa je $c$ za svako nenulto $A$; slobodna brzina bi zahtevala nezavisne koeficijente, $\frac{A_t}{2c^2}\dot\Psi^2 - \frac{A_s}{2}(\nabla\Psi)^2$, što daje $v^2 = c^2 A_s/A_t$.) Sopstveno izvođenje $\epsilon(r)$ u okviru (glavni koncept, Odeljak III) je algebarska integralna relacija (jednačina stanja) i ćuti o dinamici. Zato:

* talasna jednačina (1.1) sa određenim $A$ je **[HIPOTEZA]**;
* okvir kakav danas postoji ne odlučuje između hiperboličke, eliptične, relaksacione ili difuzivne dinamike kompresije.

### 1.2 Kvadrupol u dalekoj zoni [IZVEDENO, uz datu hipotezu]

Sa (1.2), talasna jednačina je $\Box\Psi = +4\pi G\rho/c^2$, nezavisno od ukupnog mernog hoda. Retardirano rešenje sa razvojem retardiranog vremena $t - R/c + \vec n\cdot\vec x'/c$:

$$\Psi(t,R) = +\frac{G}{c^2 R}\left[\underbrace{M}_{\text{monopol}} + \frac{n_i}{c}\underbrace{\dot D_i}_{\text{dipol}} + \frac{n_i n_j}{2c^2}\ddot Q_{ij} + \cdots\right]$$

* Monopol: $M=\text{const}$ — ne zrači. [IZVEDENO]
* Dipol: $\dot D_i = P_i = 0$ zbog održanja impulsa — **nema dipolnog zračenja**. [IZVEDENO]
* Prvi zračeći član — kvadrupol:

$$|\Psi_q| = \frac{G}{2c^4 R}\, n_i n_j \ddot Q_{ij}(t-R/c). \tag{1.3}$$

(Amplituda je nezavisna od $A$ — fiksirana je samim statičkim odnosom $B/A$.)

### 1.3 Energetski fluks i snaga

Iz (1.0), radijalni fluks odlazećeg talasa je $S_R = A\dot\Psi^2/c$, i

$$\int \left(n_i n_j \dddot{\bar Q}_{ij}\right)^2 d\Omega = \frac{8\pi}{15}\,\dddot{\bar Q}_{ij}\dddot{\bar Q}_{ij} \quad\text{[IZVEDENO]}$$

za bez-trag kvadrupol $\bar Q_{ij}$. Odavde

$$\boxed{P_{skalar} = \frac{2\pi A\,G^2}{15\,c^9}\left\langle\dddot{\bar Q}_{ij}\dddot{\bar Q}_{ij}\right\rangle = \frac{A}{F_{max}}\cdot\frac{2\pi}{3}\cdot P_{GR}} \tag{1.4}$$

gde je $P_{GR} = \frac{G}{5c^5}\langle\dddot{\bar Q}{}^2\rangle$ Peters–Mathews rezultat.

### 1.4 Posledice

* Kanonski izbor $A = F_{max}$: $P_{skalar} = (2\pi/3)\,P_{GR} \approx 2{,}09\,P_{GR}$ — pre-zrači faktorom ~2. Binarni pulsari (Hulse–Taylor $0{,}9983\pm0{,}0016$; dupli pulsar J0737−3039 $0{,}999963(63)$) ovo **isključuju** sa veoma visokom sigurnošću. [IZVEDENO uz hipotezu + kanonski $A$]
* Kompresija kao konstraint (bez kinetičkog člana, $A\rightarrow0$ u propagirajućem smislu): nema radijacione zone (§3.5), $P_{kompresija}=0$, model opstaje. **[HIPOTEZA]**
* Veza statike i zračenja je dakle oštra: *isti okvir koji fiksira statički profil ne fiksira da li kompresioni talasi postoje.* Odlučivanje je dinamičko pitanje — vidi §3.

---

## 2. Tenzorski sektor: $\epsilon_{ij}$ i $\mu_{ij}$

### 2.1 Fizička motivacija

U anizotropnim sredinama permitivnost i permeabilnost su simetrični $3\times3$ tenzori — standardna fizika materijala. U ovom okviru, gde gravitacija *jeste* odziv $\epsilon,\mu$ na raspodelu energije, anizotropan izvor (binarni sistem ima izdvojenu ravan i osu) motiviše anizotropan odziv:

$$\epsilon_{ij} = \epsilon_0(\delta_{ij} + \chi^\epsilon_{ij}), \qquad \mu_{ij} = \mu_0(\delta_{ij} + \chi^\mu_{ij}).$$

**[ULAZ]** — konstitutivni zakon. Za male perturbacije sa zajedničkim glavnim osama, perturbacija brzine prostiranja prvog reda je

$$\chi_{ij} \equiv \tfrac12(\chi^\epsilon_{ij}+\chi^\mu_{ij}), \qquad \delta v_{ij}/c = -\chi_{ij}.$$

Ovo je kandidat-konstitutivna relacija, ne opšti rezultat anizotropnog elektromagnetizma (koji zahteva analizu sopstvenih vrednosti Maxwellovog operatora). Usvojena je kao najjednostavnija i tako je označena.

### 2.2 Rastava: kompresija naspram smicanja [IZVEDENO — kinematika]

$$\chi_{ij} = \mathring\chi_{ij} + \frac{1}{3}\delta_{ij}\chi, \qquad \chi\equiv\chi_{kk}\;\text{(kompresija)},\quad \mathring\chi_{ij}\;\text{(smicanje)}.$$

* Kompresija se spreže sa skalarnom gustinom energije $\rho c^2$ (§1).
* Smicanje se spreže sa tenzorom napona $T_{ij}$ — direkcionim fluksom impulsa.

### 2.3 Lagranžijan smicanja i talasna jednačina [ULAZ]

$$L_{smicanje} = C\left[\frac{1}{c^2}(\partial_t\mathring\chi_{ij})^2 - (\partial_k\mathring\chi_{ij})^2\right] - g\,\mathring\chi_{ij}T_{ij}, \tag{2.1}$$

**Konzistentnost traga (druga runda recenzije).** Pošto je $\mathring\chi_{ii} = 0$, sprega u (2.1) automatski "vidi" samo bez-trag deo izvora: $\mathring\chi_{ij}T_{ij} = \mathring\chi_{ij}T^{TF}_{ij}$, gde je $T^{TF}_{ij} = T_{ij} - \tfrac13\delta_{ij}T_{kk}$. Jednačina kretanja (varijacija po bez-trag $\delta\mathring\chi_{ij}$) je zato izvorovana sa $T^{TF}_{ij}$, a ne sa celim $T_{ij}$ — inače bi trag od $\Box\mathring\chi_{ij} \propto T_{ij}$ dao kontradikciju $0 \propto T_{kk}$:

$$\Box\,\mathring\chi_{ij} = -\frac{g}{2C}T^{TF}_{ij} \;\Rightarrow\; \mathring\chi_{ij}(t,R) = -\frac{g}{16\pi C R}\ddot{\bar Q}_{ij}(t-R/c), \tag{2.2}$$

uz tenzorsko-virijalni identitet $\int T_{ij}d^3x = \tfrac12\ddot Q_{ij}$ [IZVEDENO iz održanja materije], čiji bez-trag deo glasi $\int T^{TF}_{ij}d^3x = \tfrac12\ddot{\bar Q}_{ij}$. (Ukupni minus sledi konvenciju retardirane Greenove funkcije iz §1; snaga zavisi od $g^2$ i nije pogodjena.) Ovo je pravo poboljšanje konstrukcije: kompresioni sektor je sada odvojen od smičućeg sektora već na nivou izvora.

### 2.4 Problem transverzalnosti — centralno otvoreno pitanje [OTVORENO]

Simetrični bez-trag 3-tenzor ima **5** komponenti, i Lagranžijan (2.1) kakav je napisan daje talasnu jednačinu svakoj od njih: **pet propagirajućih stepeni slobode**, ne dva.

Održanje materije $\partial_j T_{ij} = \partial_t(\text{gustina impulsa})_i$ vezuje **izvor** — ono *ne* nameće $\partial_i\mathring\chi_{ij} = 0$ polju. U GR, redukcija $10 \to 2$ dolazi iz difeomorfne gejdž simetrije plus konstraint jednačina; analogna struktura ovde još nije izvedena. Zato:

> **Tvrdnja "propagiraju tačno dve polarizacije" NIJE izvedena. To je glavni otvoreni problem ovog dokumenta.**

**Konstruktivna ruta (hipoteza za budući rad).** Rastaviti odziv kontinuuma prema algebarskom karakteru izvora:

| Sektor odziva | Izvor | Kandidat-karakter |
|---|---|---|
| skalarni (trag) | $\rho$ | konstraint / eliptičan (§3) |
| vektorski | gustina impulsa $T_{0i}$ | konstraint / eliptičan — *"nedostajući vektorski sektor"* |
| tenzorski (bez traga) | $T_{ij}$ | hiperboličan samo preko svog TT dela $T^{TT}_{ij}$ |

TT deo izvora, $T^{TT}_{ij}$, ima tačno dve nezavisne komponente. **Ako** je kompletan dinamički sistem takav da samo $T^{TT}_{ij}$ hrani hiperbolički (propagirajući) sektor — dok skalarni i vektorski deo izvora hrane eliptične konstraint sektore (kao što §3.5 motiviše za skalarni) — onda propagiraju tačno dve polarizacije, *bez* ručnog nametanja TT. Ovo ogleda način na koji linearno GR prebrojavanje stvarno funkcioniše, i sugeriše da "vektorski sektor" odložen u ranijim verzijama nije kasniji dodatak nego deo onoga što zatvara konstrukciju. Izvesti ovu konstraint-strukturu iz dinamike kontinuuma je sledeći istraživački problem.

**Problem je time sužen.** Rastava $6 \to 1 + 5$ (trag/smicanje) je razumevana — a §2.3 sada odvaja ta dva već na nivou izvora preko $T^{TF}_{ij}$. Pravi otvoreni korak je:

$$5 \;\longrightarrow\; 2 \;+\; 3_{\text{konstraint}}$$

— šta čini tri od pet bez-trag komponenti ne-propagirajućim. *To* je srž problema.

### 2.5 Energetski fluks — uslovno, uz izolovan TT sektor [IZVEDENO, uz rešeno §2.4]

**Ako** kompletna dinamika izoluje TT sektor, fluks odlazećeg talasa iz (2.1) je $S_R = \frac{2C}{c}\dot{\mathring\chi}{}^{TT}_{ij}\dot{\mathring\chi}{}^{TT}_{ij}$, i uz standardni ugaoni identitet

$$\int \dddot Q^{TT}_{ij}\dddot Q^{TT}_{ij}\,d\Omega = \frac{8\pi}{5}\dddot{\bar Q}_{ij}\dddot{\bar Q}_{ij} \quad\text{[IZVEDENO]},$$

snaga je

$$P_{smicanje} = \frac{g^2}{80\pi C c}\left\langle\dddot{\bar Q}{}^2\right\rangle. \tag{2.7}$$

*(v1 je imao $g^2/40\pi Cc$ — aritmetički lapsus faktora 2, nađen u recenziji; ispravljeno.)*

Poklapanje sa opservovanom Peters–Mathews snagom $P = \frac{G}{5c^5}\langle\dddot{\bar Q}{}^2\rangle$ zahteva

$$\frac{g^2}{C} = \frac{16\pi G}{c^4}. \tag{2.8}$$

Poklapanje sa GR amplitudom talasnog oblika $|\mathring\chi^{TT}_{ij}| = \frac{2G}{c^4R}|\ddot{\bar Q}{}^{TT}_{ij}|$ u (2.2) nameće **uslov poklapanja normalizacije sa GR**

$$\frac{g}{16\pi C} = \frac{2G}{c^4}. \tag{2.9}$$

Rešavanjem (2.8) i (2.9):

$$\boxed{C = \frac{c^4}{64\pi G} = \frac{F_{max}}{64\pi}, \qquad g = \frac{1}{2}.}$$

**Pošten status ovog rezultata [ULAZ ×2 → kompatibilnost]:** $C$ i $g$ su **GR-matching vrednosti** — jedna fiksirana opservovanom snagom pulsara, druga GR normalizacijom amplitude (koja postaje empirijska tek nakon §2.7). Zato saglasnost $P_{smicanje} = P_{GR}$ **nije nezavisno predviđanje** — to je **dokaz egzistencije**: tenzorski model kontinuuma *dopušta* vrednosti parametara koje reprodukuju GR tačno. Ono što ostaje nezavisno od $C, g$, i prema tome genuine prediktivno (čim se §2.4 reši):

* oblici talasnih formi (2.11) i njihova relativna faza;
* frekvencijska relacija $f_{GW} = 2f_{orb}$;
* antenska karakteristika (2.12);
* polarizacioni sadržaj (tačno dve, tenzorskog tipa) — *uslovno na §2.4*.

*(v1 je pojavu $16\pi$, kao u Einstein–Hilbertovoj akciji, nazvao "izvanrednom". Uklonjeno: pošto je GR normalizacija nametnuta, faktori $\pi$ ovde nisu nezavisna predviđanja.)*

### 2.6 Talasni oblici i antenska karakteristika [IZVEDENO — uz §2.4]

$$h_+ = \frac{4G\mu a^2\Omega^2}{c^4 R}\frac{1+\cos^2\iota}{2}\cos(2\Omega t_r), \quad h_\times = \frac{4G\mu a^2\Omega^2}{c^4 R}\cos\iota\,\sin(2\Omega t_r), \tag{2.11}$$

$$\frac{dP}{d\Omega} \propto 1 + 6\cos^2\theta + \cos^4\theta, \tag{2.12}$$

maksimalna duž orbitalne ose (osa : ekvator = 8 : 1).

### 2.7 Odziv detektora — potrebno izvođenje i nezavisan test [OTVORENO]

LIGO ne meri $\mathring\chi^{TT}_{ij}$ direktno; meri diferencijalni strain krakova, $h_I(t) = \sum_A F_I^A h_A(t)$. Okvir zato mora da izvede kako $\delta\epsilon_{ij}, \delta\mu_{ij}$ menjaju:

* brzinu svetlosti u svakom kraku (preko konstitutivnog zakona iz §2.1),
* akumuliranu fazu lasera,
* eventualno fizičke dužine krakova (ogledala su i sama vrtložna materija u istom kontinuumu),
* i konačni interferometarski signal.

Tek ako $\Delta L/L$ (ili ekvivalentni fazni odziv) izađe jednak $\chi^{TT}$, sme se modelov $\chi^{TT}$ identifikovati sa GR strain-om $h^{TT}$. Ovo izvođenje je jak **nezavisan test** okvira: u geometrijskim teorijama tipa GR odziv je automatski; ovde mora da izađe iz konstitutivne fizike.

---

## 3. Pitanje kompresionog moda

### 3.1–3.2 Grana i opservacioni status

Ako kompresija propagira kanonski ($A = F_{max}$), ukupna snaga je $P_{GR}(1 + 2\pi/3)$ — nadmoćno isključena binarnim pulsarima (Hulse–Taylor $0{,}9983\pm0{,}0016$; J0737−3039 $0{,}999963(63)$). Ako kompresija ne propagira, ukupno je tačno smičući doprinos. Napomena: LIGO/Virgo polarizacione analize nalaze podatke saglasne sa tenzorskim polarizacijama bez dokaza za skalarne/vektorske modove, mada neke mešovite hipoteze sa tenzorskom komponentom nisu konačno isključene — pulsarska granica je ovde oštrija.

### 3.3 Dve opcije

* **(a)** Kompresija propagira → isključeno, osim ako se njena kinetička normalizacija $A$ šteli daleko ispod $F_{max}$ (fino štelovanje, bez poznate motivacije).
* **(b)** Kompresija je konstraint koji ne propagira → model opstaje bez štelovanja.

### 3.4 FEM pitanje (zadržano, sada kao verifikacija)

Simulirati lokalizovanu vremenski promenljivu konfrontaciju u reaktivnom $\epsilon$–$\mu$ kontinuumu i izmeriti: (1) da li puls kompresije $\delta(\epsilon\mu)$ propagira spolja brzinom $c$ ili se opušta u mestu; (2) da li je smičući odziv anizotropan; (3) efektivni odnos smičuće i kompresione krutosti, za poređenje sa $1/32\pi$ po komponenti.

### 3.5 Kompresija kao konstraint — konzistentna, motivisana mogućnost [HIPOTEZA]

**Motivacija (tačna, ali nije dokaz).** Sopstveno statičko izvođenje okvira (glavni koncept, Odeljak III) je algebarska integralna relacija — jednačina stanja,

$$\int_{\epsilon_p}^{\epsilon}\frac{d\epsilon}{\epsilon} = \frac{1}{F_{max}}\int_0^E\frac{dE}{R_0+r},$$

bez ijednog vremenskog izvoda, retardacije ili talasne jednačine. Kinetički član u (1.0) je *dodata hipoteza*, ne deo okvira. **Međutim:** odsustvo uvedene dinamike ne dokazuje odsustvo dinamike — ista statička relacija može biti statički limes hiperbolične, relaksacione, difuzivne ili konstraint dinamike. Konstraint-čitanje je najparsimonijivija opcija i jedini neštelovani preživeli pulsarske granice; nije (još) izvod.

**Šta se čisto može pokazati [IZVEDENO, kao svojstvo eliptičnih polja].** Ako kompresija zadovoljava Poasonovu jednačinu $\nabla^2\Psi = -4\pi G\rho/c^2$ u svakom trenutku, njena multiple-ekspanzija,

$$\Psi = +\frac{G}{c^2}\left[\frac{M}{R} + \frac{n_iD_i}{R^2} + \frac{(3n_in_j-\delta_{ij})Q_{ij}(t)}{2R^3} + \cdots\right],$$

**ne sadrži $1/R$ član** — a samo $1/R$ član čini radijacionu zonu. Nametnuto eliptično polje zato nema standardnu talasnu radijacionu zonu; njegova energija ostaje vezana za blisku zonu. (v1 argument je dodatno koristio energetski fluks $S_R \sim F_{max}\dot\Psi\partial_R\Psi$ uzet iz upravo onog kinetičkog Lagranžijana čiji se kinetički član odbacuje — taj korak nije bio legitiman. Čista tvrdnja je gornja: nema $1/R$ člana, nema radijacione zone. Jača tvrdnja $P_{kompresija}\equiv0$ u potpuno energetski konzistentnoj teoriji zahteva kompletan dinamički sistem.)

**Problem kauzalnosti [OTVORENO — ozbiljno].** Ako $\Psi$ prati $\rho(t)$ trenutno, a $\Psi$ direktno određuje merljivu veličinu $V_{ee} = c\,e^{-\Psi}$, onda promena izvora proizvodi merljivu promenu proizvoljno daleko, trenutno. v1 napomena "isto kao Njutnov limes GR" je nedovoljna: u GR *pun* sistem konstrainta plus evolucionih jednačina garantuje kauzalnu propagaciju fizičkih observabli, a takav kompletan sistem ovde još ne postoji. Za sporo promenljive izvore kvazi-statičko polje je korektan vodeći red; ali kauzalno upotpunjenje — veoma verovatno uključujući istu vektorsku/constraint strukturu kao §2.4 — je otvoren problem, ne detalj.

**Fizička interpretacija (stabilnost vrtloga).** Pik u $\epsilon,\mu$ je ono što drži vrtlog, održavan lokalno konfrontacionim fluksom $\breve u$. Slika "kompresija = svojstvo stanja kontinuuma, smicanje = propagirajuća deformacija" je fizički koherentna (analogija elastičnosti: inkompresibilan medijum podržava samo S-talase) i odgovara parsimoniji okvira — ali njen *dinamički dokaz* je upravo otvoreni problem iz §2.4 + §3.5.

---

## 4. Rezime: izvedeno, ulaz, otvoreno

| Stavka | Status | Rezultat |
|---|---|---|
| Nezračenje skalarnog monopola/dipola | **[IZVEDENO]** | održanje mase i impulsa |
| Skalarna kvadrupolna amplituda | **[IZVEDENO, uz talasnu hipotezu]** | $|\Psi_q| = \frac{G}{2c^4R}n_in_j\ddot Q_{ij}$ |
| Skalarna radijaciona snaga | **[zavisi od HIPOTEZE]** | $P = (A/F_{max})\cdot\frac{2\pi}{3}P_{GR}$; kanonski $A$ isključen pulsarima |
| Dinamika kompresije | **[OTVORENO]** | statika fiksira samo $B/A = -4\pi/F_{max}$; dinamiku okvir kakav jeste ne određuje |
| Kompresija kao konstraint | **[HIPOTEZA]** | konzistentna, motivisana, neštelovani preživeli; eliptično polje nema $1/R$ radijacionu zonu |
| Kauzalno upotpunjenje konstrainta | **[OTVORENO — ozbiljno]** | trenutni merljivi $\Psi$ nije prihvatljiv bez punog konstraint sistema |
| Tenzorska polja $\epsilon_{ij},\mu_{ij}$, konstitutivni zakon | **[ULAZ]** | simetrični 3×3; $\delta v_{ij}/c = -\chi_{ij}$ u prvom redu |
| Dve polarizacije / TT | **[OTVORENO — centralni problem]** | napisani Lagranžijan propagira 5 komponenti; konstraint-struktura tek treba da se izvede (ruta: skalarni/vektorski konstrainti + TT-hranjeni hiperbolički sektor) |
| Smičuća krutost i sprega | **[ULAZ ×2]** | $C = F_{max}/64\pi$, $g = 1/2$ — GR-matching vrednosti (amplitudni uslov postaje empirijski tek nakon §2.7); saglasnost sa GR je kompatibilnost, ne predviđanje |
| Snaga smicanja i talasni oblici | **[IZVEDENO, uslovno na §2.4]** | $P = \frac{G}{5c^5}\langle\dddot{\bar Q}{}^2\rangle$; jednačine (2.11)–(2.12) |
| Predviđanja nezavisna od $C,g$ | **[IZVEDENO, uslovno na §2.4]** | oblici talasnih formi, $f_{GW}=2f_{orb}$, antenska karakteristika, polarizacioni sadržaj |
| Odziv detektora $\chi^{TT}\to$ strain | **[OTVORENO]** | mora se izvesti; jak nezavisan test |
| Reakcija zračenja (2.5PN) iz smičućeg sektora | **[OTVORENO]** | standardno, još neurađeno |
| Vektorski (gravitomagnetni) sektor | **[OTVORENO]** | verovatno deo konstraint-strukture, §2.4 |

---

## Dodatak A. Provere dimenzija

* $G\ddot Q/c^4R$: $[G/c^4]=T^2/(ML)$; $\times[ML^2/T^2]=L$; $\div L = 1$ (bezdimenziono polje). ✓
* $S_R = A\dot\Psi^2/c$: $[A/c]=\frac{ML}{T^2}\frac{T}{L}=\frac{M}{T}$; $\times[1/T^2]\times[L^2]=\frac{ML^2}{T^3}$ = vat nakon integracije po prostornom uglu. ✓
* $C = c^4/64\pi G$: $[c^4/G]=[F_{max}]=\frac{ML}{T^2}$; u $L_{smicanje}$, $[C/c^2][\partial_t\chi]^2=\frac{M}{L}\frac{1}{T^2}=\frac{M}{LT^2}$ = gustina energije. ✓
* Sprega $g\,\mathring\chi_{ij}T_{ij}$: $[T_{ij}]$ = gustina energije, $g$ bezdimenziono. ✓

## Dodatak B. Konvencije

* $\bar Q_{ij} = \int\rho(x_ix_j - \tfrac13\delta_{ij}r^2)d^3x$ — redukovani kvadrupol.
* Kružni binarni sistem: $\bar Q_{xx} = \frac{\mu a^2}{2}\cos2\Omega t$, $\bar Q_{yy} = -\frac{\mu a^2}{2}\cos2\Omega t$, $\bar Q_{xy} = \frac{\mu a^2}{2}\sin2\Omega t$; $\langle\dddot{\bar Q}_{ij}\dddot{\bar Q}_{ij}\rangle = 32\mu^2a^4\Omega^6$ (sabrane sve devet komponente).
* Kepler: $\Omega^2 = GM/a^3$.
* Znaci amplituda prate konvenciju retardiranog rešenja; fizika je u magnitudama.
* Opservacione reference: Hulse–Taylor odnos $0{,}9983\pm0{,}0016$ (Weisberg & Huang 2016, arXiv:1606.02744); dupli pulsar J0737−3039 odnos $0{,}999963(63)$ (Kramer et al. 2021); LIGO/Virgo polarizacioni testovi (GWTC-3, LIGO DCC P2100275).

---

*Pripremljeno za odeljak `explorations-with-AI/` repozitorijuma Foundations of Existence. v2 ugrađuje nezavisnu spoljnu recenziju, a v2.1 drugu rundu recenzije; potvrđene korekcije su navedene u §0.2, a centralna primedba recenzije (neizvedena TT redukcija) je usvojena kao glavni otvoreni problem dokumenta (§2.4), sada sužen na korak $5 \to 2 + 3_{konstraint}$.*
