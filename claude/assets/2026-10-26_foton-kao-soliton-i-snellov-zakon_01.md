# Zakrivljenost putanje Energieelement-a u gradijentu indeksa

<!-- tab: Zakrivljenost putanje Energieelement-a u gradijentu indeksa -->

# Zakrivljenost putanje Energieelement-a u gradijentu indeksa

2026-10-27 · @someone

Putanja Energieelement-a savija se ka većem indeksu prelamanja, sa zakrivljenošću jednakom poprečnom gradijentu od ln n. Ovaj dokument izvodi taj rezultat (relacija (10) Snellovog dokumenta) korak po korak iz modela poprečnog kraka i pokazuje da je identičan standardnoj jednačini zraka.

## 1. Postavka

Energieelement je u modelu „tenka" sveden na dve strane, A i B, razmaknute za širinu w normalno na pravac kretanja. Uvodimo dva jedinična vektora:

- t̂ — pravac kretanja (tangenta na putanju);
- ν̂ — normala na t̂, usmerena ka strani na koju se putanja savija, odnosno ka centru zakrivljenosti C.

Indeks prelamanja n(x, y) menja se proizvoljno u ravni. Svaka strana ide lokalnom brzinom u = c/n tačke u kojoj se nalazi.

## 2. Geometrija: obe strane se okreću oko istog centra

Relacija (2) iz dokumenta sledi iz geometrije krutog kraka. Ako strana A ide brže od strane B, krak se zakreće: tokom kratkog vremena dt obe strane opišu lukove oko istog centra C, sa istim uglom dφ. Brža strana je na spoljašnjem luku, sporija na unutrašnjem (slika dole).

Neka je R poluprečnik putanje središta kraka. Pošto obe strane opišu isti ugao:

```latex
u_A\,dt = \left(R + \tfrac{w}{2}\right)d\varphi, \qquad u_B\,dt = \left(R - \tfrac{w}{2}\right)d\varphi
```

Oduzimanjem dobijamo relaciju (2):

```latex
\frac{d\varphi}{dt} = \frac{u_A - u_B}{w}
```

Sabiranjem dobijamo kretanje središta. Njegova brzina je u = (u\_A + u\_B)/2, pa je u·dt = R·dφ, odnosno ds = R·dφ. To je definicija zakrivljenosti:

```latex
\kappa = \frac{d\varphi}{ds} = \frac{1}{R} = \frac{u_A - u_B}{w\,u}
```

[Embedded widget: krak AB u trenucima t i t + dt, oko centra zakrivljenosti C](node/0b4746db-b6a6)

Strana A ide po luku poluprečnika R + w/2, strana B po luku R − w/2; obe opišu isti ugao dφ, pa brža strana pređe duži put.

## 3. Linearizacija: širina se skraćuje

Za mali w zakrivljenost zavisi samo od izvoda ln n u smeru ν̂, a w se skraćuje. Ako je w mnogo manje od rastojanja na kome se n primetno menja, razliku brzina razvijamo u prvi red. Strana B je za w/2 pomerena u smeru ν̂ (ka C), strana A za w/2 u suprotnom smeru:

```latex
u_B \approx u + \frac{w}{2}\frac{\partial u}{\partial\nu}, \qquad u_A \approx u - \frac{w}{2}\frac{\partial u}{\partial\nu} \quad\Rightarrow\quad u_A - u_B \approx -\,w\,\frac{\partial u}{\partial\nu}
```

Zamenom u izraz za κ:

```latex
\kappa = -\frac{1}{u}\frac{\partial u}{\partial\nu} = -\frac{\partial \ln u}{\partial\nu}
```

Pošto je n = c/u, važi ln n = ln c − ln u, pa je −∂ ln u = ∂ ln n:

```latex
\kappa = \frac{\partial \ln n}{\partial \nu}
```

κ je pozitivno zato što je ν̂ usmeren ka C, a C leži na strani većeg n. Odatle pravilo: putanja se uvek savija ka većem n, odnosno ka manjoj brzini.

**Zašto logaritam.** Brzina okretanja dφ/dt zavisi od apsolutne razlike brzina, ali zakrivljenost je okretanje po pređenom putu, a put po jedinici vremena je u. Odlučuje zato relativna razlika Δu/u, a relativna promena je izvod logaritma. Posledica: ako bi se cela sredina usporila dvostruko uz isti relativni gradijent, putanja bi bila ista, samo bi se prelazila sporije.

## 4. Zašto samo poprečni deo gradijenta

Putanju zakreće samo komponenta gradijenta normalna na pravac kretanja. Gradijent ∇ ln n u nekoj tački može biti usmeren bilo kako u odnosu na t̂, pa ga rastavljamo na dve komponente (slika dole):

- **Komponenta duž kretanja, ∇∥ ln n.** Strane A i B leže jedna pored druge, na istom mestu duž t̂. Ova komponenta im menja brzinu podjednako, pa razlike brzina nema i nema okretanja: krak se samo ubrzava ili usporava.
- **Poprečna komponenta, ∇⊥ ln n.** A i B leže na različitim mestima duž nje i dobijaju različite brzine. Samo ona zakreće putanju.

[Embedded widget: razlaganje ∇ ln n na komponentu duž kretanja i poprečnu komponentu](node/8b58826f-8e98)

Komponenta duž t̂ deluje na A i B jednako; poprečna komponenta ih razdvaja po brzini i zato jedina savija putanju.

Vektorski, zakrivljenost i smer savijanja dobijaju se zajedno:

```latex
\frac{d\hat t}{ds} = \kappa\,\hat\nu = \nabla_\perp \ln n, \qquad \kappa = |\nabla_\perp \ln n|, \qquad \hat\nu = \frac{\nabla_\perp \ln n}{|\nabla_\perp \ln n|}
```

To je jednačina (10). Vektor ν̂ se ne bira proizvoljno: on je smer poprečnog gradijenta, i tu leži centar zakrivljenosti.

## 5. Isto što i standardna jednačina zraka

Model „tenka" daje tačno standardnu jednačinu zraka geometrijske optike. U udžbenicima ona glasi:

```latex
\frac{d}{ds}\big(n\,\hat t\big) = \nabla n
```

Izvod proizvoda daje (dn/ds)·t̂ + n·dt̂/ds. Pošto je dn/ds = t̂·∇n, prvi član je upravo komponenta gradijenta duž kretanja, ∇∥ n. Kad je prebacimo na desnu stranu, ostaje:

```latex
n\frac{d\hat t}{ds} = \nabla n - \nabla_\parallel n = \nabla_\perp n \quad\Rightarrow\quad \frac{d\hat t}{ds} = \frac{\nabla_\perp n}{n} = \nabla_\perp \ln n
```

Standardna optika do iste jednačine dolazi preko Fermatovog principa ili talasnog fronta; ovde je izvedena iz kinematike dve strane konačnog Energieelement-a.

## 6. Provera na tri poznata slučaja

Jednačina (10) reprodukuje Snellov zakon, gravitaciono skretanje i fatamorganu.

**Slojevita sredina, n(x).** Gradijent je duž x, a t̂ = (cos θ, sin θ). Poprečna komponenta ima iznos (n′/n)·sin θ, a ds = dx/cos θ:

```latex
\frac{d\theta}{dx} = -\frac{n'}{n}\tan\theta \;\Rightarrow\; \cot\theta\,d\theta = -\frac{dn}{n} \;\Rightarrow\; n\sin\theta = \text{const}
```

To je relacija (9) Snellovog dokumenta.

**Gravitaciono skretanje.** Za malo skretanje ukupni ugao je zbir zakrivljenosti duž skoro prave putanje. Sa ln n = k₁·GM/(c²r):

```latex
\Delta\alpha = \int\kappa\,ds \approx \int_{-\infty}^{\infty} \frac{\partial \ln n}{\partial y}\,dx = 2k_1\frac{GM}{c^2 Y}
```

Za k₁ = 2 dobija se 4GM/(c²Y).

**Fatamorgana.** Iznad zagrejanog puta vazduh je ređi pri tlu, pa n raste naviše. ∇⊥ ln n je usmeren naviše, i zrak koji ide koso nadole savija se naviše, ka većem n: oko vidi nebo „na putu".

## 7. Granice važenja i status

Rezultat važi za mali w i unutar modela poprečnog kraka.

- **Mali w.** Linearizacija iz odeljka 3 važi kada je w mnogo manje od dužine n/|∇n| na kojoj se indeks primetno menja. Za oštrije promene koristi se puna formula κ = (u\_A − u\_B)/(w·u) iz odeljka 2, i tada w ne mora da se skrati.
- **Status.** Izvedeno je: MODEL poprečnog kraka ⇒ jednačina zraka. Odeljak 2 pokazuje da je relacija (2) geometrijska posledica krutog kraka koji se okreće oko zajedničkog centra. Da je sam Energieelement takav krut poprečni krak i dalje je premisa; izvesti to iz dinamike solitona ostaje otvoren zadatak.

