# Eksponencijalni profil iz zakrivljenosti i prag za nastanak para

<!-- tab: Eksponencijalni profil iz zakrivljenosti i prag za nastanak para -->

# Eksponencijalni profil iz zakrivljenosti i prag za nastanak para

2026-10-27 · @someone

Zakrivljenost putanje Energieelement-a, κ = |∇⊥ ln n|, uz zakon inverznog kvadrata daje eksponencijalni profil brzine v = c·e^(−R\_k/r), a sa njim i eksponencijalnu raspodelu ε i μ. Prag za nastanak para elektron-pozitron, 2·m\_e·c² = 1,022 MeV, u zvaničnoj fizici je izveden iz zakona održanja; empirijska je samo masa elektrona.

## 1. Od κ do eksponencijalnog profila

Iz κ = |∇⊥ ln n| eksponencijalna funkcija sledi direktno, uz jedan dodatni ulaz: poprečni gradijent ln n opada po zakonu inverznog kvadrata. Tada je:

```latex
\frac{d\ln n}{dr} = -\frac{R_k}{r^2} \;\Rightarrow\; \ln n = \frac{R_k}{r} \;\Rightarrow\; v = \frac{c}{n} = c\,e^{-R_k/r}
```

Ako se ε i μ ponašaju isto, iz n = c·√(εμ) sledi:

```latex
\varepsilon(r) = \varepsilon_0\,e^{R_k/r}, \qquad \mu(r) = \mu_0\,e^{R_k/r}
```

To je oblik raspodele iz modela FOUNDATIONS.

**Status.** Novi put daje logaritam, odnosno eksponent, nezavisno od prvobitnog argumenta (integracija dε/ε). Zakon 1/r² ostaje zajednička premisa oba puta.

**Orbita na R = R\_k.** U ovom profilu kružna putanja leži tačno na R = R\_k, jer uslov κ = 1/R daje R\_k/R² = 1/R. R\_k zato nije samo parametar profila, nego i poluprečnik putanje.

## 2. Granica 2·m\_e·c² u zvaničnoj fizici

Granica je izvedena, ne empirijska; empirijska je samo masa elektrona.

**Šta je izvedeno.** Prag sledi iz održanja energije i impulsa zajedno sa E = mc². U sistemu centra mase ukupni impuls je nula, pa nastali par u najboljem slučaju miruje i najmanja energija je energija mirovanja dve čestice, 2·m\_e·c². Za sudar dva fotona, sa uglom θ između njih, uslov je invarijantan:

```latex
s = 2E_1E_2(1-\cos\theta) \ge (2m_ec^2)^2
```

Za čeoni sudar (θ = 180°) to je E₁·E₂ ≥ (m\_e·c²)².

Iz istih zakona sledi i da jedan foton sam u vakuumu ne može da napravi par: energija i impuls ne mogu se istovremeno održati. Zato mu treba treće telo:

| Proces | Prag |
| --- | --- |
| Dva fotona, centar mase | √s = 2·m\_e·c² = 1,022 MeV |
| Jedan foton uz teško jezgro | praktično 1,022 MeV |
| Jedan foton uz elektron | 4·m\_e·c² = 2,044 MeV |

Uz elektron je prag dvostruko veći jer i taj elektron dobija deo impulsa.

**Šta je empirijsko.** Samo vrednost m\_e·c² = 0,511 MeV. Standardni model ne objašnjava zašto elektron ima baš tu masu: ona je slobodan parametar (jačina sprege elektrona sa Higgsovim poljem), određen merenjem.

## 3. Šta to znači za model

Prag ne određuje energija pojedinačnog fotona, nego invarijantna energija para, √s: energija u sistemu centra mase. To je verovatno ono što model naziva ukupnim konfrontacionim fluksom.

- Dva fotona od po 0,6 MeV mogu da naprave par u čeonom sudaru, a ne mogu ako idu skoro paralelno.
- I u modelu je konfrontacija najjača kada su fotoni suprotno usmereni.

**Konkretan test.** Ako je E iz uslova E > 4·F\_max·R₀ upravo √s, model mora dati 1,022 MeV za prag.

- Sa F\_max = c⁴/G ≈ 1,21·10⁴⁴ N to zahteva R₀ ≈ 3·10⁻⁵⁸ m, oko 23 reda veličine ispod Plankove dužine (1,6·10⁻³⁵ m).
- Postojanje praga je zato izvedeno iz modela, a njegova vrednost je otvorena: u vrtlogu možda učestvuje neka lokalna sila umesto c⁴/G, ili R₀ treba drugačije definisati.

Otvoreno pitanje: koju silu i koje R₀ treba uzeti da prag izađe tačno 1,022 MeV.

