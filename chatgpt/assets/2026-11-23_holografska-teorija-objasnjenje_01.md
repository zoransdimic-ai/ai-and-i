# Četiri gravitaciona testa — pronađena izvođenja iz „Osnova postojanja”

**Status dokumenta:** pregled rekonstruisan iz sačuvanog Poglavlja 5 i tragova ranijih razgovora. Ovo **nije doslovan transkript svih izvornih razgovora**. Formule preuzete iz sačuvanog pregleda označene su kao takve; međukoraci koji nisu sačuvani nisu predstavljeni kao izvorni.

**Primarni izvor:** [Poglavlje 5 — Gravitacija](https://github.com/zoransdimic-ai/foundations-of-existence/blob/main/explorations-with-AI/Claude/Chats_consolidated/05-gravitacija.md). U njemu su navedeni razgovori od 22.07.2025. i 21.09.2025.

## Polazne jednačine modela

Za klaster energije $\mathbf E$:

$$
\epsilon(r)=\epsilon_0\exp\!\left(\frac{\mathbf E}{F_{\max}r}\right),\qquad
\mu(r)=\mu_0\exp\!\left(\frac{\mathbf E}{F_{\max}r}\right).
$$

$$
v(r)=\frac{1}{\sqrt{\epsilon(r)\mu(r)}}
=c\exp\!\left(-\frac{\mathbf E}{F_{\max}r}\right)
=c\exp\!\left(-\frac{GM}{c^2r}\right),\qquad
G=\frac{c^4}{F_{\max}},\quad \mathbf E=Mc^2.
$$

U istom poglavlju zapisani su i diferencijalni elementi:

$$
d\tau=dt\,e^{-GM/(c^2r)},\qquad
ds=e^{-2GM/(c^2r)}\sqrt{dr^2+r^2d\phi^2}.
$$

**Važna napomena o konzistentnosti izvora:** U odeljku o Šapirovom kašnjenju Poglavlja 5 pojavljuje se i $v(r)\approx c\,e^{-2GM/(c^2r)}$, što se ne poklapa sa prethodno navedenim $v(r)=c\,e^{-GM/(c^2r)}$. Ova razlika faktora 2 mora biti razrešena pre predstavljanja sva četiri rezultata kao posledice *jednog* istog profila brzine. Takođe, navedeni izrazi za $ds$ i $d\tau$ zahtevaju proveru definicija koordinatnog i lokalnog vremena.

## 1. Pound–Rebka: gravitacioni pomak energije

U Dodatku B Poglavlja 5 sačuvan je sledeći niz:

$$
T(r)=T_\infty\,e^{-\mathbf E/(F_{\max}r)},\qquad
E_\gamma(r)T(r)=h.
$$

Odatle

$$
E_\gamma(r)=E_{\gamma,\infty}\,e^{\mathbf E/(F_{\max}r)}
=E_{\gamma,\infty}\,e^{GM/(c^2r)}.
$$

Diferenciranjem:

$$
\frac{dE_\gamma}{dr}
=-\frac{\mathbf E}{F_{\max}r^2}E_\gamma(r)
=-\frac{GM}{c^2r^2}E_\gamma(r)
=-\frac{g(r)}{c^2}E_\gamma(r).
$$

Za mali visinski razmak $H$ u skoro konstantnom polju:

$$
\frac{\Delta E_\gamma}{E_\gamma}\approx-\frac{gH}{c^2}.
$$

Ako se navodi apsolutna veličina pomaka:

$$
\boxed{\left|\frac{\Delta E_\gamma}{E_\gamma}\right|
=\frac{9.81\cdot22.5}{(299792458)^2}
\approx2.456\times10^{-15}.}
$$

**Izvor:** Poglavlje 5, Dodatak B, „Numerička provera — Pound–Rebka“.

## 2. Šapirovo kašnjenje

U sačuvanom razgovoru iz septembra 2025. zabeležen je pristup preko efektivne dužine i logaritamskog integrala. Neka je $b$ najmanje rastojanje svetlosne putanje od centra Sunca, a $l$ koordinata duž približno prave putanje, pa je

$$
r(l)=\sqrt{b^2+l^2}.
$$

U sačuvanoj varijanti zapisan je element sa eksponentom $-2GM/(c^2r)$:

$$
ds(l)=e^{-2GM/(c^2r(l))}\,dl.
$$

Za slabo polje, u prvom redu:

$$
\int_0^L e^{-2GM/(c^2\sqrt{b^2+l^2})}\,dl
\approx L-\frac{2GM}{c^2}
\operatorname{arsinh}\!\left(\frac{L}{b}\right).
$$

Za $L\gg b$ važi $\operatorname{arsinh}(L/b)\approx\ln(2L/b)$. Sačuvani izraz za ukupno kašnjenje na putanji tamo–nazad jeste:

$$
\boxed{\Delta T\approx\frac{4GM}{c^3}
\ln\!\left(\frac{4L_1L_2}{b^2}\right).}
$$

U starijem zapisu oznaka $R_S$ korišćena je u logaritmu umesto $b$:

$$
\Delta T\approx\frac{4GM}{c^3}
\ln\!\left(\frac{4L_1L_2}{R_S^2}\right).
$$

Sačuvan numerički rezultat VBA proračuna:

$$
\boxed{\Delta T=2.47402029881505\times10^{-4}\ \mathrm s
\approx247.4\ \mu\mathrm s.}
$$

**Važno:** Sam izvod preko $ds$ nije automatski izvod vremena propagacije. Da bi formula za $\Delta T$ sledila, mora biti precizirano koji vremenski element i koja brzina se integrišu. Poglavlje 5 na ovom mestu meša profile sa eksponentima 1 i 2; zato logaritamski rezultat ovde prenosimo kao **zabeležen**, a ne kao nezavisno verifikovan izvod iz jedinstvene početne jednačine.

## 3. Gravitaciono skretanje svetlosti

Ideja je da gradijent $\epsilon(r)$ i $\mu(r)$ pravi gradijent brzine preko

$$
v(r)=\frac1{\sqrt{\epsilon(r)\mu(r)}}.
$$

Sačuvani pregled pominje dva doprinosa: (a) promenu brzine, odnosno refrakciju/Fermatov princip; (b) promenu energije fotona, uz odnos $E(r)v(r)=\mathrm{const}$. Za ukupni rezultat u pregledu stoji

$$
\boxed{\alpha=\frac{4GM}{c^2b}\approx1.75''\quad
\text{za svetlost na obodu Sunca}.}
$$

Ovo je **zabeležen konačni rezultat**; potpuni međukoraci razdvajanja dva doprinosa nisu sadržani u Poglavlju 5.

Provera važne razlike: za jednostavan izotropni optički model s indeksom

$$
n(r)=\frac{c}{v(r)}\approx1+\frac{kGM}{c^2r},
$$

standardna aproksimacija malih uglova duž pravolinijske putanje daje

$$
\alpha\approx\int_{-\infty}^{\infty}\partial_b\ln n\,dl
\quad\Longrightarrow\quad
|\alpha|\approx\frac{2kGM}{c^2b}.
$$

Prema tome, profil $v=c\,e^{-GM/(c^2r)}$ daje iz samog refrakcionog člana $2GM/(c^2b)$, dok profil sa eksponentom 2 daje $4GM/(c^2b)$. Drugi, energetski doprinos koji se pominje u modelu potrebno je posebno matematički dokazati da bi se dobio ukupni faktor 4 iz prvog profila.

## 4. Precesija Merkurove orbite

Sačuvani dodatak Poglavlja 5 polazi od klasičnog Lagranžijana po jedinici mase:

$$
\mathcal L_{/m}=\frac12(\dot r^2+r^2\dot\phi^2)+\frac{GM}{r}.
$$

Pošto nema eksplicitne $\phi$-zavisnosti:

$$
r^2\dot\phi=\ell=\mathrm{const},\qquad
\dot\phi_{\mathrm{n.p.}}=\frac\ell{r^2}.
$$

U sačuvanoj modifikaciji prostora i vremena:

$$
ds=e^{-2GM/(c^2r)}\sqrt{dr^2+r^2d\phi^2},\qquad
d\tau=e^{-GM/(c^2r)}dt.
$$

U izvornom konsolidovanom tekstu zatim je **navedena** relacija

$$
\frac{d\phi}{d\tau}=\frac\ell{r^2}e^{4GM/(c^2r)}
$$

i rezultat

$$
d\phi=d\phi_{\mathrm{n.p.}}e^{3GM/(c^2r)}
\approx d\phi_{\mathrm{n.p.}}\left(1+\frac{3GM}{c^2r}\right).
$$

Prijavljeni dodatni ugao po orbiti:

$$
\boxed{\Delta\phi=\frac{6\pi GM}{c^2a(1-e^2)}.}
$$

Sa $a\approx5.79\times10^{10}\ \mathrm m$, $e\approx0.2056$, dobija se poznata vrednost anomalne precesije Merkura od približno $43''$ po veku.

**Važna matematička napomena:** Poslednji rezultat nije eksplicitno izveden iz prikazanog integrala $\oint 3GM/(c^2r)\,d\phi_{\mathrm{n.p.}}$ u sačuvanom tekstu. Za Keplerovu orbitu $r=p/(1+e\cos\phi)$, $p=a(1-e^2)$, direktno integrisanje *tako zapisanog* integranda daje $6\pi GM/(c^2p)$, ali treba nezavisno opravdati modifikovanu ugaonu jednačinu i primenu očuvanja momenta. Dakle, ovo je prenet formalizam i rezultat, a ne potvrda da je čitav model dinamički izveden bez dodatnih pretpostavki.

## Gde su izvođenja sačuvana

- **22.07.2025.** — „Hajde da razmotrimo kretanje s…“ i „Light Deflection in Gravitational Field“.
- **21.09.2025.** — „Time perception in young children“.
- **17.09.2025.** — u ranijoj prepisci ponovljeno Šapirovo izvođenje i brojčani VBA rezultat.
- **GitHub:** [Poglavlje 5, kompletan konsolidovan izvor](https://raw.githubusercontent.com/zoransdimic-ai/foundations-of-existence/refs/heads/main/explorations-with-AI/Claude/Chats_consolidated/05-gravitacija.md).

**Zaključak o poreklu:** Povraćeni su glavni matematički koraci i rezultati za sva četiri testa, ali ne i potpuni doslovni transkripti svake originalne sesije. Naročito za Šapirovo kašnjenje i skretanje svetlosti treba proveriti faktor 2 u eksponentu, a za precesiju punu dinamičku opravdanost modifikovane ugaone jednačine.
