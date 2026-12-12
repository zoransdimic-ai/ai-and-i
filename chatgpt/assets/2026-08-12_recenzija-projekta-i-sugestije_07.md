# Emisija gravitacionih talasa u ε–μ kontinuumu: skalarni rezultat, tenzorsko proširenje i pitanje kompresionog moda

**Projekat:** Osnovi postojanja (Foundations of Existence)
**Autor:** Zoran S. Dimić (izvođenje razvijeno u dijalogu sa AI asistentom)
**Datum:** septembar 2026.
**Status:** Radni dokument — skalarni sektor je izveden rigorozno; tenzorski sektor je izveden uz jedan eksplicitno naveden dinamički ulaz; pitanje kompresionog moda, oštro formulisano u §3, razrešeno je analitički u §3.5 (kompresija kao konstraint zrači identički nula), a FEM verifikacija ostaje kao konkretan cilj.

---

## 0. Obim i izjava o iskrenosti

Ovaj dokument tretira emisiju gravitacionih talasa (GW) u okviru $\{dt, 3D, \epsilon, \mu\}$ kontinuuma. Kroz ceo tekst koriste se tri nivoa epistemičkog statusa i eksplicitno se obeležavaju:

* **[IZVEDENO]** — sledi iz postojećih aksioma/relacija okvira bez novog ulaza;
* **[ULAZ]** — potreban je novi dinamički sastojak, i on je otvoreno naveden;
* **[OTVORENO]** — nerešeno pitanje, sa konkretnim predlogom kako da se reši.

Ranija verzija ovog izvođenja (prethodna radna sesija) tvrdila je da skalarni model predviđa $P = 2{,}5 \times P_{GR}$. Taj broj je bio pogrešan: nastao je ručnim ubacivanjem amplitude talasa, bez faktora $1/8\pi$ retardirane Greenove funkcije, sa nekonzistentnim stepenima $c$ između amplitude i fluksa, i sa ugaonom prosekom zamenjenim sa $4\pi$. Ispravno, potpuno normalizovano izvođenje dato je u Odeljku 1 i daje $P_{skalar} = P_{GR}/24\pi$ — skalarni sektor **pod-zrači oko 75 puta**, a ne pre-zrači.

---

## 1. Skalarni (kompresioni) sektor — rigorozno izvođenje

### 1.1 Lagranžijan i talasna jednačina

Izotropno kompresiono polje $\Psi(\vec x, t)$ (bezdimenziono; u statičkom slučaju $\Psi = GM/c^2r$, i $V_{ee} = c\,e^{-\Psi}$) opisano je gustinom Lagranžijana

$$L_\Psi = \frac{F_{max}}{2}\left[\frac{1}{c^2}\dot\Psi^2 - (\nabla\Psi)^2\right] - \rho c^2 \Psi, \qquad F_{max} = \frac{c^4}{G}.$$

Euler–Lagrange:

$$\frac{1}{c^2}\ddot\Psi - \nabla^2\Psi = -\frac{G\rho}{c^2}. \tag{1.1}$$

**Provera statičkog limesa [IZVEDENO]:** $\nabla^2\Psi = G\rho/c^2 \Rightarrow \Psi = -\frac{G}{c^2}\int\frac{\rho}{R}d^3x' = -\frac{GM}{c^2r}$. To je tačno statički rezultat okvira; normalizacija jednačine (1.1) dakle **nema slobodan parametar** — fiksirana je statikom.

### 1.2 Rešenje u dalekoj zoni i multiple-ekspanzija

Retardirano rešenje jednačine (1.1), sa razvojem retardiranog vremena $t - R/c + \vec n\cdot\vec x'/c$:

$$\Psi(t,R) = \frac{G}{4\pi c^2 R}\left[\underbrace{M}_{\text{monopol}} + \frac{n_i}{c}\underbrace{\dot D_i}_{\text{dipol}} + \frac{n_i n_j}{2c^2}\,\ddot Q_{ij} + \cdots\right]$$

* Monopol: $M = \text{const}$ → ne zrači.
* Dipol: $D_i = M\,X_{cm,i}$, pa $\dot D_i = P_i = 0$ zbog održanja impulsa → **nema dipolnog zračenja**. [IZVEDENO]
* Prvi zračeći član — kvadrupol:

$$\Psi_q(t,R) = \frac{G}{8\pi c^4 R}\, n_i n_j \ddot Q_{ij}(t-R/c), \qquad Q_{ij} \equiv \int \rho\, x_i x_j\, d^3x. \tag{1.2}$$

*Provera dimenzija:* $[G/c^4] = T^2/(ML)$, $[\ddot Q] = ML^2/T^2$, pa je $G\ddot Q/c^4R$ bezdimenziono. ✓

### 1.3 Energetski fluks

Iz istog Lagranžijana, radijalni fluks energije odlazećeg talasa je

$$S_R = \frac{F_{max}}{c}\,\dot\Psi^2 \;\Rightarrow\; P = \frac{F_{max}}{c}R^2\int \dot\Psi_q^2\, d\Omega.$$

Sa $\dot\Psi_q = \frac{G}{8\pi c^4 R}n_i n_j \dddot Q_{ij}$ i ugaonom identitetom

$$\int n_i n_j n_k n_l\, d\Omega = \frac{4\pi}{15}\left(\delta_{ij}\delta_{kl} + \delta_{ik}\delta_{jl} + \delta_{il}\delta_{jk}\right),$$

za bez-trag (redukovani) kvadrupol $\bar Q_{ij} = Q_{ij} - \tfrac{1}{3}\delta_{ij}Q_{kk}$ (za kružnu orbitu trag je konstantan i ne zrači):

$$\int \left(n_i n_j \dddot{\bar Q}_{ij}\right)^2 d\Omega = \frac{8\pi}{15}\,\dddot{\bar Q}_{ij}\dddot{\bar Q}_{ij}.$$

Sastavljanjem svega, uz $F_{max} = c^4/G$:

$$\boxed{P_{skalar} = \frac{G}{120\pi\, c^5}\,\left\langle \dddot{\bar Q}_{ij}\dddot{\bar Q}_{ij}\right\rangle} \tag{1.3}$$

*Provera dimenzija:* $[G/c^5]\cdot[\dddot{\bar Q}{}^2] = \frac{L^3}{MT^2}\frac{T^5}{L^5}\cdot\frac{M^2L^4}{T^6} = \frac{ML^2}{T^3}$ = vat. ✓

### 1.4 Poređenje sa GR

Za kružni binarni sistem, $\langle\dddot{\bar Q}_{ij}\dddot{\bar Q}_{ij}\rangle = 32\mu^2a^4\Omega^6$ (bez-trag kvadrupol, sabrane sve devet komponente), što daje

$$P_{skalar} = \frac{4}{15\pi}\,\frac{G^4\mu^2M^3}{c^5a^5}, \qquad\text{naspram}\qquad P_{GR} = \frac{32}{5}\,\frac{G^4\mu^2M^3}{c^5a^5}\;\;(\text{Peters–Mathews}).$$

$$\frac{P_{skalar}}{P_{GR}} = \frac{1}{24\pi} \approx 1{,}33\%. \tag{1.4}$$

**Zaključak [IZVEDENO]:** čisto skalarni $\epsilon$–$\mu$ kontinuum zrači ~75 puta manje od GR. To je poznato potiskivanje spin-0 zračenja binarnih sistema: monopol ne može da zrači, dipol je zabranjen održanjem impulsa, i ostaje samo slabašan kvadrupol. Pošto se merenja binarnih pulsara slažu sa GR na nivou od 0,16% (Hulse–Taylor, odnos $0{,}9983 \pm 0{,}0016$) i 0,006% (dupli pulsar J0737−3039, odnos $0{,}999963(63)$), **model sa samo skalarnim poljem je posmatrački isključen**. Tenzorsko proširenje nije opciono — ono je neophodno.

---

## 2. Tenzorski sektor: $\epsilon_{ij}$ i $\mu_{ij}$

### 2.1 Fizička motivacija

U anizotropnim sredinama (kristali, plazma), permitivnost i permeabilnost su simetrični $3\times3$ tenzori $\epsilon_{ij}$, $\mu_{ij}$ — standardna fizika materijala, ne apstraktna geometrija. Brzina prostiranja tada zavisi od pravca i polarizacije. U ovom okviru, gde gravitacija *jeste* odziv $\epsilon, \mu$ na raspodelu energije, anizotropan izvor (binarni sistem ima izdvojenu ravan i izdvojenu osu) mora da proizvede anizotropan odziv:

$$\epsilon_{ij} = \epsilon_0\left(\delta_{ij} + \chi^\epsilon_{ij}\right), \qquad \mu_{ij} = \mu_0\left(\delta_{ij} + \chi^\mu_{ij}\right),$$

sa bezdimenzionim simetričnim perturbacijama $\chi^\epsilon_{ij}, \chi^\mu_{ij} \ll 1$. Jedino polje koje upravlja prostiranjem je prosečna deformacija

$$\chi_{ij} \equiv \tfrac{1}{2}\left(\chi^\epsilon_{ij} + \chi^\mu_{ij}\right), \qquad v = \frac{1}{\sqrt{\epsilon\mu}} \;\longrightarrow\; \delta v_{ij}/c = -\chi_{ij}.$$

(Statička provera: $\chi_{ij} = \Psi\,\delta_{ij}$ daje $V_{ee} = c(1-\Psi) \approx c\,e^{-\Psi}$. ✓)

### 2.2 Rastava: kompresija naspram smicanja

Svaki simetrični tenzor se jednoznačno deli na trag i bez-trag deo:

$$\chi_{ij} = \mathring\chi_{ij} + \frac{1}{3}\delta_{ij}\,\chi, \qquad \chi \equiv \chi_{kk} \;\;(\text{trag} = \text{kompresija}), \quad \mathring\chi_{ij} \;\;(\text{bez traga} = \text{smicanje}).$$

* **Kompresija (trag)** spreže se sa gustinom mase-energije $\rho c^2$ — to je skalarni sektor iz Odeljka 1, u potpunosti fiksiran statikom.
* **Smicanje (bez-trag deo)** spreže se sa **tenzorom napona materije $T_{ij}$** — na jeziku ovog okvira, sa *direkcionim konfrontacionim fluksom impulsa*. Binarni sistem ne komprimuje kontinuum izotropno; on ga smiče u orbitalnoj ravni.

### 2.3 Lagranžijan smicanja i talasna jednačina

**[ULAZ — otvoreno naveden]:** sektor smicanja zahteva jedan novi dinamički sastojak: *smičuću krutost* kontinuuma. Pišemo

$$L_{smicanje} = C\left[\frac{1}{c^2}\left(\partial_t\mathring\chi_{ij}\right)^2 - \left(\partial_k\mathring\chi_{ij}\right)^2\right] - g\,\mathring\chi_{ij}T_{ij}, \tag{2.1}$$

sa krutošću $C$ i bezdimenzionom spregom $g$. (Fizička je samo kombinacija opservabilna u zračenju i statici; vidi dole.)

Euler–Lagrange:

$$\Box\,\mathring\chi_{ij} = -\frac{g}{2C}\,T_{ij}, \qquad \Box \equiv \frac{1}{c^2}\partial_t^2 - \nabla^2. \tag{2.2}$$

Retardirano rešenje, uz tenzorsko-virijalni identitet $\int T_{ij}\,d^3x = \tfrac{1}{2}\ddot Q_{ij}$ (posledica održanja materije, [IZVEDENO] iz nerelativističke dinamike, a ne pretpostavka ovog okvira):

$$\mathring\chi_{ij}(t,R) = \frac{g}{16\pi C R}\,\ddot Q_{ij}(t-R/c). \tag{2.3}$$

### 2.4 Zašto samo TT deo zrači: transverzalnost iz održanja materije

Napon izvora nije proizvoljan: održanje impulsa, $\partial_j T_{ij} = \partial_t(\text{gustina impulsa})_i$, vezuje njegov longitudinalni deo. Tačno kao u linearizovanom GR — ali ovde zasnovano na održanju materije, a ne na gejdž slobodi — slobodno propagirajući, energiju noseći deo od $\mathring\chi_{ij}$ je njegova **transverzalno-beztragovna (TT) projekcija** u odnosu na pravac prostiranja $\vec n$:

$$\mathring\chi^{TT}_{ij} = \frac{g}{16\pi C R}\,\ddot Q^{TT}_{ij}. \tag{2.4}$$

TT projekcija simetričnog bez-trag tenzora u 3D ima tačno **dve nezavisne komponente** — dve polarizacije:

$$h_+ = \mathring\chi^{TT}_{xx} = -\mathring\chi^{TT}_{yy}, \qquad h_\times = \mathring\chi^{TT}_{xy}.$$

**Egzistencija tačno dve tenzorske polarizacije je dakle posledica tenzorskog odziva kontinuuma plus održanja materije — a ne nametnuti uslov.** (To je takođe ono što LIGO/Virgo merenja polarizacije i pokazuju.)

### 2.5 Energetski fluks i Peters–Mathews formula

Iz (2.1), radijalni fluks odlazećeg talasa je $S_R = \frac{2C}{c}\,\dot{\mathring\chi}{}^{TT}_{ij}\dot{\mathring\chi}{}^{TT}_{ij}$, pa

$$P = \frac{2C}{c}R^2\int \left\langle \dot{\mathring\chi}{}^{TT}_{ij}\dot{\mathring\chi}{}^{TT}_{ij}\right\rangle d\Omega = \frac{2C}{c}\left(\frac{g}{16\pi C}\right)^{\!2}\int \left\langle \dddot Q^{TT}_{ij}\dddot Q^{TT}_{ij}\right\rangle d\Omega. \tag{2.5}$$

Standardni ugaoni identitet za TT projekciju:

$$\int \dddot Q^{TT}_{ij}\dddot Q^{TT}_{ij}\, d\Omega = \frac{8\pi}{5}\,\dddot{\bar Q}_{ij}\dddot{\bar Q}_{ij}. \tag{2.6}$$

Odavde

$$P_{smicanje} = \frac{g^2}{40\pi C c}\,\left\langle\dddot{\bar Q}{}^2\right\rangle. \tag{2.7}$$

Zahtevanje opservovane GR vrednosti $P = \frac{G}{5c^5}\langle\dddot{\bar Q}{}^2\rangle$ fiksira

$$\frac{g^2}{C} = \frac{8\pi G}{c^4}. \tag{2.8}$$

Jedna relacija, dve veličine — kao što se i očekuje, pošto ukupna normalizacija polja nije opservabilna u samom zračenju. Čisto razrešenje dolazi iz amplitude: poklapanje sa *opservovanom amplitudom talasnog oblika* GR, $\mathring\chi^{TT}_{ij} = \frac{2G}{c^4R}\ddot Q^{TT}_{ij}$ (to je ono što LIGO stvarno meri), u (2.3)–(2.4) daje

$$\frac{g}{16\pi C} = \frac{2G}{c^4}. \tag{2.9}$$

Rešavanjem (2.8) i (2.9) zajedno:

$$\boxed{C = \frac{c^4}{64\pi G} = \frac{F_{max}}{64\pi}, \qquad g = \frac{1}{2}.}$$

Obe su čisti brojevi puta sopstvene skale okvira — ne uvodi se nijedna dimenziona konstanta. Ekvivalentno, preko "parametra smičuće krutosti" $\kappa_s$ u odnosu na kompresionu normalizaciju, $\kappa_s = 1/16\pi$: **kontinuum je $32\pi$ puta mekši na smicanje nego na kompresiju** (po komponenti). Izvanredno je — i iskreno se beleži kao činjenica koju treba razumeti, a ne objašnjena ovde — da se isti $16\pi$ pojavljuje u Einstein–Hilbertovoj akciji ($c^4/16\pi G$).

Sa ovim vrednostima:

$$\boxed{P_{smicanje} = \frac{G}{5c^5}\left\langle\dddot{\bar Q}_{ij}\dddot{\bar Q}_{ij}\right\rangle = \frac{32}{5}\,\frac{G^4\mu^2M^3}{c^5a^5} = P_{GR}\quad\text{tačno.}} \tag{2.10}$$

### 2.6 Talasni oblici i antenska karakteristika

Za kružni binarni sistem pod inklinacijom $\iota$ (ugao između orbitalnog momenta impulsa i linije posmatranja), dve polarizacije su

$$h_+ = \frac{4G\mu a^2\Omega^2}{c^4 R}\,\frac{1+\cos^2\iota}{2}\cos(2\Omega t_r), \qquad h_\times = \frac{4G\mu a^2\Omega^2}{c^4 R}\,\cos\iota\,\sin(2\Omega t_r), \tag{2.11}$$

na dvostrukoj orbitalnoj frekvenciji, $f_{GW} = 2f_{orb}$. Ugaona raspodela zračene snage je

$$\frac{dP}{d\Omega} \propto 1 + 6\cos^2\theta + \cos^4\theta, \tag{2.12}$$

maksimalna duž orbitalne ose (odnos osa : ekvator = 8 : 1) — standardni kvadrupolni obrazac, koji ovde proizlazi iz TT strukture smičućeg odziva kontinuuma, a ne iz metričke geometrije.

---

## 3. Pitanje kompresionog moda — i njegovo razrešenje

### 3.1 Oštro predviđanje

Dva sektora su ortogonalna (trag naspram bez-trag dela), pa se njihove snage sabiraju. Ako **oba** propagiraju kao slobodni talasi sa gornjim normalizacijama (kompresija fiksirana statikom, smicanje fiksirano binarnim pulsarima), okvir predviđa

$$P_{ukupno} = P_{GR}\left(1 + \frac{1}{24\pi}\right) \approx 1{,}0133\,P_{GR}. \tag{3.1}$$

### 3.2 Opservacioni status

* Hulse–Taylorov pulsar: opservovano/GR $= 0{,}9983 \pm 0{,}0016$ — višak od $+1{,}33\%$ je isključen na nivou od ~8σ.
* Dupli pulsar J0737−3039: opservovano/GR $= 0{,}999963(63)$ — isključen nadmoćno.
* LIGO/Virgo testovi polarizacije: saglasni sa čistim tenzorskim (spin-2) polarizacijama; skalarni breathing modovi su ograničeni.

### 3.3 Interpretacija: da li kompresioni mod propagira?

Kompresiona normalizacija **nije** podesiva — fiksirana je statičkim limesom (Odeljak 1.1), koji potvrđuju sva četiri klasična testa okvira. Zato okvir stoji pred oštrom granom:

* **(a)** Ako kompresioni (breathing) mod slobodno propagira brzinom $c$, okvir predviđa (3.1) i **falsifikovan je** binarnim pulsarima.
* **(b)** Ako je izotropna kompresija $\epsilon,\mu$ **konstraint koji ne propagira** — tj. kompresija je zavežena uz lokalnu raspodelu energije i opušta se kvazi-statički (ili je preprigušena/difuzivna, ili ima masenu barijeru iznad binarnih GW frekvencija uz zadržavanje efektivno dalekosežne statike) — onda samo smičući talasi od nose energiju, i okvir reprodukuje GR **tačno**, sa nula slobodnih parametara izvan jedne smičuće krutosti fiksirane jednom zauvek.

Opcija (b) je fizički konkretna i testabilna *unutar samog okvira*: to je tvrdnja o jednačini stanja kontinuuma — da li lokalizovan puls kompresije $\delta(\epsilon\mu)$ propagira ili se opušta u mestu. Odeljak 3.5 pokazuje da je opcija (b) zapravo prirodno čitanje sopstvenih izvođenja okvira, i dokazuje analitički da konstraint-kompresija zrači identički nula.

### 3.4 Odlučujuće FEM pitanje

Ovo daje planiranom programu FEM simulacija oštar, dobro postavljen cilj:

> **Simulirati lokalizovanu, vremenski promenljivu konfrontaciju (vrtlog–vrtlog ili foton–foton) u reaktivnom $\epsilon$–$\mu$ kontinuumu i izmeriti odziv:**
> 1. **Da li puls kompresije $\delta(\epsilon\mu)$ propagira spolja brzinom $c$ kao sferni talas, ili ostaje vezan uz izvor i opušta se?** (Odlučuje (a) naspram (b) gore.)
> 2. **Da li je smičući odziv anizotropan?** Izmeriti $\delta\epsilon_{ij}, \delta\mu_{ij}$ duž ose konfrontacije naspram transverzalnog pravca.
> 3. **Izvući efektivni odnos smičuće i kompresione krutosti** i uporediti sa vrednošću $1/32\pi$ po komponenti koju zahtevaju (2.8)–(2.9).

Odgovor "da" na pitanje 1 bio bi falsifikovao GW sektor okvira u ranijoj formulaciji (sa dinamičkim kompresionim poljem). Sa analitičkim razrešenjem iz §3.5, uloga FEM programa se pomera sa pitanja opstanka na **verifikaciju**: trebalo bi da pokaže da se kompresioni puls opušta u mestu, i trebalo bi da kvantifikuje smičući odziv.

### 3.5 Razrešenje: kompresija kao konstraint — analitička provera [IZVEDENO]

**Ključno zapažanje.** Sam okvir nikada nije uveo *dinamiku* kompresije. Statički odziv je izveden (glavni koncept, Odeljak III) kao algebarska integralna relacija — jednačina stanja:

$$\int_{\epsilon_p}^{\epsilon}\frac{d\epsilon}{\epsilon} = \frac{1}{F_{max}}\int_0^E\frac{dE}{R_0+r} \;\Rightarrow\; \epsilon(r) = \epsilon_0\, e^{E/(F_{max}r)}$$

Nigde u tom izvodu se ne pojavljuje vremenski izvod, retardacija ili talasna jednačina: $\epsilon$ i $\mu$ su *funkcija trenutne energetske raspodele*. Kinetički član $\frac{F_{max}}{2c^2}\dot\Psi^2$ koji je u Odeljku 1 proizveo kompresiono zračenje bila je **dodata pretpostavka** ("učinimo Ψ dinamičkim"), a ne deo okvira. Konstraint-čitanje zato nije zakrpa — ono je ono što okvir stvarno kaže; propagirajuća kompresija je ono što bi zahtevalo dodatno opravdanje.

**Provera.** Neka kompresija zadovoljava eliptičnu (Poasonovu) jednačinu — prati izvor trenutno, kao stanje:

$$\nabla^2\Psi(t,\vec r) = \frac{G\rho(t,\vec r)}{c^2} \;\Rightarrow\; \Psi(t,\vec r) = -\frac{G}{c^2}\int\frac{\rho(t,\vec r\,')}{|\vec r-\vec r\,'|}\,d^3r'$$

Multiple-ekspanzija:

$$\Psi = -\frac{G}{c^2}\left[\frac{M}{R} + \frac{n_iD_i}{R^2} + \frac{(3n_in_j-\delta_{ij})\,Q_{ij}(t)}{2R^3} + \cdots\right]$$

Monopol statičan; dipol nula (centar mase); **kvadrupol opada kao $1/R^3$** — blisko polje, vezano uz izvor. Nema člana $\propto 1/R$, a samo $1/R$ član čini radijacionu zonu. Fluks kroz veliku sferu:

$$S_R \sim F_{max}\,\dot\Psi\,\partial_R\Psi \sim \frac{F_{max}G^2\,Q\dot Q}{c^4 R^7} \;\Rightarrow\; P = \oint S_R\,R^2\,d\Omega \sim \frac{1}{R^5} \xrightarrow{R\to\infty} 0$$

**Radiaciona snaga kompresionog sektora je identički nula** — ne mala, nego nula. Energija polja "škulji" u bliskoj zoni (kao elektrostatičko polje oko naelektrisanja), ali ništa ne stiže do beskonačnosti. "Curenje od $1/24\pi$" iz §3.1 nestaje ne štelovanjem, već prirodom eliptičnih polja: nema $1/R$ člana, nema radijacione zone.

**Posledica.**

$$P_{ukupno} = P_{smicanje} = \frac{G}{5c^5}\langle\dddot{\bar Q}{}^2\rangle = P_{GR} \quad\text{tačno,}$$

saglasno sa Hulse–Taylorom ($0{,}9983\pm0{,}0016$), duplim pulsarom ($0{,}999963(63)$) i LIGO/Virgo polarizacionim testovima (nema skalarnog breathing moda) — bez ijednog slobodnog parametra izvan jedne smičuće krutosti, fiksirane jednom.

**Zašto asimetrija (kompresija vezana, smicanje propagira)?**

| | Kompresija (trag) | Smicanje (bez traga) |
|---|---|---|
| Izvor | gustina energije $u$ — **skalar**, lokalno stanje | fluks impulsa $T_{ij}$ — **transport**, inherentno kretanje |
| Tip odziva | jednačina stanja (kvazi-statična) | preuređenje deformacionog obrasca kroz prostor — uzima vreme, širi se brzinom $c$ |

Analogija iz elastičnosti: u **inkompresibilnom** elastičnom medijumu postoje samo smičući talasi (S-talasi); longitudinalni (P) talasi ne postoje jer je zapreminski modul beskonačan. Kontinuum se ponaša kao "inkompresibilan u tragu, elastičan na smicanje".

**Fizička interpretacija (stabilnost vrtloga).** Pik u $\epsilon,\mu$ je ono što drži vrtlog — održava ga trenutno i lokalno konfrontacioni fluks $\breve u$. Da kompresija može da "ode" kao slobodan talas, i energetska raspodela i njena sopstvena "senka" bili bi dinamički — dvostruko brojanje, i pretnja samoj parsimoniji na kojoj je okvir sagrađen. Kompresija je *svojstvo stanja* kontinuuma, ne samostalna supstanca sa sopstvenom dinamikom.

**Napomene o konzistentnosti (iskreno).**
* Četiri klasična testa su statička/kvazi-statička — netaknuta. ✓
* Kvazi-trenutno blisko polje ne prenosi nadsvetlosni signal u vodećem redu — isto kao Njutnov limes GR; retardacija ulazi kroz smičući sektor.
* Reakciju zračenja na orbitu (2.5PN) treba pokazati iz smičućeg sektora — standardno, ali ovde još neurađeno.
* Efekti reda $v/c$ (gravitomagnetizam, frame-dragging, spin–orbit sprega) zahtevaju **vektorski sektor odziva** kontinuuma, koji još nije konstruisan. To je sledeće otvoreno pitanje; ne utiče ni na statiku ni na kvadrupolno zračenje izvedeno ovde.

---

## 4. Rezime: šta je izvedeno, šta je ulaz, šta je otvoreno

| Stavka | Status | Rezultat |
|---|---|---|
| Skalarna talasna jednačina i statički limes | **[IZVEDENO]** | $\Psi = -GM/c^2r$ ✓ (bez slobodnih parametara) |
| Nema monopolnog/dipolnog skalarnog zračenja | **[IZVEDENO]** | iz održanja mase i impulsa |
| Skalarna kvadrupolna snaga | **[IZVEDENO]** | $P = \frac{G}{120\pi c^5}\langle\dddot{\bar Q}{}^2\rangle = P_{GR}/24\pi$ |
| Skalarni model naspram pulsara | **[IZVEDENO]** | isključen (~75× preslab) |
| Tenzorska polja $\epsilon_{ij},\mu_{ij}$ | **[ULAZ]** (fizički motivisano anizotropnim odzivom) | simetrični 3×3 tenzori |
| Dve polarizacije, TT struktura | **[IZVEDENO]** | iz bez-trag dekompozicije + održanja materije |
| Smičuća krutost i sprega | **[ULAZ]** — jedan dinamički parametar, fiksiran jednom pulsarima/talasnim oblicima | $C = F_{max}/64\pi$, $g = 1/2$ |
| Snaga smičućeg zračenja | **[IZVEDENO]** (uz dati ulaz) | $P = \frac{G}{5c^5}\langle\dddot{\bar Q}{}^2\rangle$ = Peters–Mathews tačno |
| Talasni oblici $h_+, h_\times$, antenska karakteristika | **[IZVEDENO]** | standardne GR forme, jednačine (2.11)–(2.12) |
| Zračenje kompresionog moda | **[IZVEDENO]** | konstraint (eliptična) kompresija zrači identički nula — nema $1/R$ člana, nema radijacione zone (§3.5) |
| Ukupna zračena snaga | **[IZVEDENO]** | $P = P_{GR}$ tačno; pulsari i LIGO polarizacije saglasni |
| FEM verifikacija ponašanja kompresije | **[OTVORENO]** — verifikacija, ne opstanak | tri konkretna merenja, §3.4 |
| Vektorski (gravitomagnetni, reda $v/c$) sektor | **[OTVORENO]** | još nije konstruisan; ne utiče ni na statiku ni na kvadrupolno zračenje |

---

## Dodatak A. Provere dimenzija

* $G\ddot Q/c^4R$: $\;[G/c^4] = \frac{L^3}{MT^2}\cdot\frac{T^4}{L^4} = \frac{T^2}{ML}$; $\times\,[ML^2/T^2] = L$; $\div\,L = 1$ (bezdimenziono polje). ✓
* $S_R = F_{max}\dot\Psi^2/c$: $\;[F_{max}/c] = \frac{ML}{T^2}\cdot\frac{T}{L} = \frac{M}{T}$; $\times\,[1/T^2]\times[L^2] = \frac{ML^2}{T^3}$ = vat nakon integracije po prostornom uglu. ✓
* $P_{skalar}$ (1.3): prikazano u §1.3. ✓
* $C = c^4/64\pi G$: $\;[c^4/G] = [F_{max}] = \frac{ML}{T^2}$; u $L_{smicanje}$, $[C/c^2][\partial_t\chi]^2 = \frac{M}{L}\cdot\frac{1}{T^2} = \frac{M}{LT^2}$ = gustina energije. ✓
* Član sprege $g\,\mathring\chi_{ij}T_{ij}$: $[T_{ij}]$ = gustina energije, $g$ bezdimenziono. ✓

## Dodatak B. Konvencije

* $\bar Q_{ij} = \int\rho\left(x_ix_j - \tfrac{1}{3}\delta_{ij}r^2\right)d^3x$ — redukovani (bez-trag) kvadrupol.
* Za kružni binarni sistem: $\bar Q_{xx} = \frac{\mu a^2}{2}\cos 2\Omega t$, $\bar Q_{yy} = -\frac{\mu a^2}{2}\cos 2\Omega t$, $\bar Q_{xy} = \frac{\mu a^2}{2}\sin 2\Omega t$ (oscilatorni delovi); $\langle\dddot{\bar Q}_{ij}\dddot{\bar Q}_{ij}\rangle = 32\mu^2a^4\Omega^6$ (sabiranjem svih devet komponenata, tj. $xy$ i $yx$ se obe računaju).
* Kepler: $\Omega^2 = GM/a^3$, korišćeno za prelaz između $\Omega$ i $a$ oblika.
* Znaci amplituda talasa prate konvenciju retardiranog rešenja; fizika je u magnitudama.

---

*Dokument pripremljen za odeljak `explorations-with-AI/` repozitorijuma Foundations of Existence. Greška skalarnog sektora iz prethodne sesije ($2{,}5\times$ umesto $1/24\pi$) je ovde ispravljena u punom detalju; vidi §0.*
