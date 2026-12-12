---
title: "Precesija Merkurove orbite"
assistant: "ChatGPT (OpenAI)"
created_utc: "2026-01-18T02:06:02.345138Z"
updated_utc: "2026-04-26T22:01:03.926867Z"
conversation_uuid: "696c4009-43ec-8326-9055-83f7c83fcad7"
messages: 2
message_records: 2
model: "gpt-5-2"
models: ["gpt-5-2"]
model_source: "export"
model_note: "Oznake zabeležene u izvozu."
topic: ["physics"]
branch_messages_omitted: 0
thinking_blocks: 0
thinking_blocks_unreadable: 0
thinking_kind: "none"
language: "en"
source: "ChatGPT data export, 2026-11-30"
processed_by: "Codex (OpenAI)"
---

# Precesija Merkurove orbite

## [1] Zoran — 2026-01-18T02:06:01.844000Z

Molim te da ovo prevedeš na spski jezik:




**Mercury orbit precession**



It was/is observed that planets’ orbits around the Sun are ellipses.
Applying Lagrangian to the “classical”, Newton-Leibniz(*) physics, one gets the clear confirmation that the angular momentum is **the constant of motion**, and that the orbit is an ellipse. And that there is no precession.

* Newton had formulated the law of gravitation
* Leibniz had introduced “vis viva”, which is a conserved phenomenon, proportional to the mass of a body and to the squared velocity of that body. 
Newton strongly (fiercely)(irrationally) opposed to that “concept”, rejected that “concept”. That irrationality was the result of Newton’s ego and vanity, and it caused a noticeable stagnation in the development of physics, due to the fact that Newton and his followers had a very strong influence on scientific community, but, eventually, about 100 years after the famous “Newton-Leibniz calculus controversy”, Leibniz’s “vis viva” was finally recognized as the most fundamental fact of existence: the **energy**. Concretely, Leibniz’s “vis viva” is that what is known as: kinetic energy.
After the kinetic energy, also the potential energy is introduced, along with the realization/apprehension that energy is conserved.
And, Lagrange has introduced his method for calculating the dynamics, through simple equations which reflect (state) the energy conservation: 
L = T – V, where T is the kinetic energy, and V is the potential energy, 
and that from that also follows that the spatial change of energy has to be equal to the change in time of the change of energy along the change in time of spatial coordinate:
$$ \frac{\partial L}{\partial X} = \frac{d}{dt}\frac{\partial L}{\partial \dot{X}}$$
(After this chat, I will present to you the most fundamental way of derivation of both Lagrangian and of wave-equation)
So, Kepler’s observations and measurements revealed that planetary orbits are ellipses.
Ellipse is a closed 2D-line, a line in plane.
So, we will use the plane coordinate system, in which the position $s(r, \phi)$ is determined with $r$, and $\phi$
In such coordinate system, the change of position $ds$ is:
$$ds = \sqrt{dr^2 + r^2 d\phi^2}$$
The change in time, $\frac{ds}{dt}$, is:
$$\frac{ds}{dt} = \dot s = \frac{\sqrt{dr^2 + r^2 d\phi^2}}{dt} $$
$$\dot s = \sqrt{\frac{dr^2}{dt^2} + \frac{r^2 d\phi^2}{dt^2}}$$
$$\dot s = \sqrt{(\frac{dr}{dt})^2 + (\frac{r d\phi}{dt})^2}$$
$$\dot s = \sqrt{\dot r^2 +r^2 \dot \phi^2}$$
$$\dot s^2 = \dot r^2 + r^2 \dot \phi^2$$
The change of position in time is the velocity, so the kinetic energy $T$ is
$$T = \frac{1}{2} m \dot s^2$$
Gravitational potential energy is 
$$V = - \frac{GMm}{r}$$
So,
$$L = T - V = \frac{1}{2} m \dot s^2 + \frac{GMm}{r}$$
Let us divide this equation with $m$:
$$\frac{L}{m} = L_{/m} = \frac{1}{2} \dot s^2 + \frac{GM}{r}$$
Since we are interested in precession angle, now we should derive the terms of the equation
$$\frac{d}{dt} \frac{\partial L_{/m}}{\partial \dot \phi} = \frac{\partial L_{/m}}{\partial \phi}$$
that is, we should derive the term
$$\frac{\partial L_{/m}}{\partial \phi}$$
and the term $\frac{\partial L_{/m}}{\partial \dot \phi}$ (and then its derivative $\frac{d}{dt}$)
In order to determine these partial derivatives, we should first derive the total derivative of $L_{/m}$:
$$dL_{/m} = d \left (  \frac{1}{2} \dot s^2 + \frac{GM}{r}\right )$$
$$dL_{/m} = \dot s d\dot s - \frac{GM}{r^2}dr$$
We immediately see that the partial derivatives $\frac{\partial}{\partial \phi}$ and $\frac{\partial}{\partial \dot \phi}$ of the last term in the previous equation $\frac{GM}{r^2}dr$ will be 0, so we will focus only on the term $\dot s d\dot s $ :
$$\dot s d\dot s = \dot r d\dot r + r dr \dot \phi^2 + r^2 \dot \phi d \dot \phi$$
We see that 
1)	there is no $d \phi$ in the last equation, so $\frac{\partial L_{/m}}{\partial \phi} = 0$
2)	only the last term of the equation has $d \dot \phi$, so $\frac{\partial L_{/m}}{\partial \dot \phi} = r^2 \dot \phi$
So, we get that the equation
$$\frac{d}{dt} \frac{\partial L_{/m}}{\partial \dot \phi} = \frac{\partial L_{/m}}{\partial \phi}$$
is
$$\frac{d}{dt} (r^2 \dot \phi) = 0$$
From that follows that $ r^2 \dot \phi = const.$, and that is the well known **constant of motion**: the angular momentum divided by the mass $m$:  $l_{/m} = r^2 \dot \phi$ 
So, in this case, the case when there is no precession, we have that $\dot \phi = \frac{d\phi}{dt} = \frac{l_{/m}}{r^2}$
Let us denote the $\phi$ in this case as $\phi_{n.p.}$, where the subscript $n.p.$ means “no precression”-case.
So: $\dot \phi_{n.p.} = \frac{d\phi_{n.p.}}{dt} = \frac{l_{/m}}{r^2}$
--------------------------
For the case when “the path element” is:
$$ds = \sqrt{ dr^2 + r d\phi^2} e^{-2 \frac{GM}{c^2 r}}$$
that is:
$$ds^2 = (dr^2 + r d\phi^2) e^{-4 \frac{GM}{c^2 r}}$$
and when the time is:
$$d\tau = dt e^{-\frac{GM}{c^2 r}}$$
we will get that:
$$\frac{d\phi}{d\tau} = \frac{l_{/m}}{r^2} e^{4 \frac{GM}{c^2 r}}$$
where $\frac{l_{/m}}{r^2}$ is $\frac{d\phi_{n.p.}}{dt}$
that is:
$$\frac{d\phi}{dt e^{-\frac{GM}{c^2 r}}} = \frac{d\phi_{ n.p.}}{dt} e^{4 \frac{GM}{c^2 r}}$$
that is:
$$d\phi = d\phi_{n.p.} e^{3 \frac{GM}{c^2 r}}$$
     \[
     \Delta \phi \approx \frac{3GM}{c^2} \oint \frac{d\phi_{\text{n.p.}}}{r} = \frac{6\pi GM}{c^2 a(1 - e^2)}
     \]  
   - For Mercury (\( a = 5.79 \times 10^{10} \, \text{m}, e = 0.2056 \)):  
     \[
     \Delta \phi \approx 43 \, \text{arcseconds/century},
     \]  

## [0] ChatGPT (OpenAI) — 2026-01-18T02:06:02.205418Z — gpt-5-2

**Precesija Merkurove orbite**

Primećeno je da su orbite planeta oko Sunca elipse.  
Primenom Lagranžijana na „klasičnu“, Njutn–Lajbnicovu(*) fiziku, dobija se jasna potvrda da je ugaoni moment **konstanta kretanja**, i da je putanja elipsa. I da nema precesije.

* Njutn je formulisao zakon gravitacije  
* Lajbnic je uveo pojam *vis viva*, koji predstavlja sačuvanu veličinu, proporcionalnu masi tela i kvadratu njegove brzine.  

Njutn se tom „konceptu“ snažno (žestoko)(iracionalno) protivio i odbacio ga. Ta iracionalnost bila je posledica Njutnovog ega i sujete i izazvala je primetnu stagnaciju u razvoju fizike, jer su Njutn i njegovi sledbenici imali veoma jak uticaj na naučnu zajednicu. Ipak, oko 100 godina nakon čuvene „kontroverze Njutn–Lajbnic o računu“, Lajbnicova *vis viva* je konačno prepoznata kao najfundamentalnija činjenica postojanja: **energija**. Konkretno, Lajbnicova *vis viva* je ono što danas zovemo kinetička energija.

Posle kinetičke energije uvedena je i potencijalna energija, uz shvatanje da se energija održava (da je sačuvana veličina).

Lagranž je zatim uveo svoju metodu za računanje dinamike, pomoću jednostavnih jednačina koje odražavaju zakon održanja energije:

\[
L = T - V,
\]

gde je \( T \) kinetička energija, a \( V \) potencijalna energija, i iz toga sledi da prostorna promena energije mora biti jednaka vremenskoj promeni promene energije po vremenu prostorne koordinate:

\[
\frac{\partial L}{\partial X} = \frac{d}{dt}\frac{\partial L}{\partial \dot{X}}.
\]

(Posle ovog četa predstaviću ti najfundamentalniji način izvođenja i Lagranžijana i talasne jednačine.)

Dakle, Keplerova posmatranja i merenja pokazala su da su planetarne orbite elipse.  
Elipsa je zatvorena dvodimenziona linija, linija u ravni.  
Zato koristimo ravan polarni koordinatni sistem, u kome je položaj \( s(r,\phi) \) određen sa \( r \) i \( \phi \).

U tom koordinatnom sistemu element puta je:

\[
ds = \sqrt{dr^2 + r^2 d\phi^2}.
\]

Promena u vremenu, \( \frac{ds}{dt} \), iznosi:

\[
\frac{ds}{dt} = \dot s = \frac{\sqrt{dr^2 + r^2 d\phi^2}}{dt},
\]

\[
\dot s = \sqrt{\frac{dr^2}{dt^2} + \frac{r^2 d\phi^2}{dt^2}},
\]

\[
\dot s = \sqrt{\left(\frac{dr}{dt}\right)^2 + \left(\frac{r d\phi}{dt}\right)^2},
\]

\[
\dot s = \sqrt{\dot r^2 + r^2 \dot \phi^2},
\]

\[
\dot s^2 = \dot r^2 + r^2 \dot \phi^2.
\]

Promena položaja u vremenu je brzina, pa je kinetička energija:

\[
T = \frac{1}{2} m \dot s^2.
\]

Gravitaciona potencijalna energija je:

\[
V = - \frac{GMm}{r}.
\]

Dakle,

\[
L = T - V = \frac{1}{2} m \dot s^2 + \frac{GMm}{r}.
\]

Podelimo ovu jednačinu sa \( m \):

\[
\frac{L}{m} = L_{/m} = \frac{1}{2} \dot s^2 + \frac{GM}{r}.
\]

Pošto nas zanima ugao precesije, sada treba da izračunamo članove jednačine

\[
\frac{d}{dt} \frac{\partial L_{/m}}{\partial \dot \phi}
= \frac{\partial L_{/m}}{\partial \phi}.
\]

Odnosno, treba da izračunamo

\[
\frac{\partial L_{/m}}{\partial \phi}
\quad \text{i} \quad
\frac{\partial L_{/m}}{\partial \dot \phi}
\]

(i zatim njihov vremenski izvod).

Da bismo odredili ove parcijalne izvode, prvo izvodimo totalni diferencijal od \( L_{/m} \):

\[
dL_{/m} = d \left( \frac{1}{2} \dot s^2 + \frac{GM}{r} \right),
\]

\[
dL_{/m} = \dot s \, d\dot s - \frac{GM}{r^2} dr.
\]

Odmah vidimo da će parcijalni izvodi
\( \frac{\partial}{\partial \phi} \) i
\( \frac{\partial}{\partial \dot \phi} \)
poslednjeg člana \( -\frac{GM}{r^2} dr \) biti nula, pa se fokusiramo samo na član \( \dot s \, d\dot s \):

\[
\dot s \, d\dot s = \dot r \, d\dot r + r \, dr \, \dot \phi^2 + r^2 \dot \phi \, d\dot \phi.
\]

Vidimo da:

1) u ovoj jednačini nema \( d\phi \), pa je  
\[
\frac{\partial L_{/m}}{\partial \phi} = 0,
\]

2) samo poslednji član sadrži \( d\dot \phi \), pa je  
\[
\frac{\partial L_{/m}}{\partial \dot \phi} = r^2 \dot \phi.
\]

Dakle, jednačina

\[
\frac{d}{dt} \frac{\partial L_{/m}}{\partial \dot \phi}
= \frac{\partial L_{/m}}{\partial \phi}
\]

postaje

\[
\frac{d}{dt} (r^2 \dot \phi) = 0.
\]

Iz toga sledi da je \( r^2 \dot \phi = \text{konst.} \), što je dobro poznata **konstanta kretanja**: ugaoni moment podeljen masom \( m \):

\[
l_{/m} = r^2 \dot \phi.
\]

Dakle, u slučaju bez precesije važi

\[
\dot \phi = \frac{d\phi}{dt} = \frac{l_{/m}}{r^2}.
\]

Označimo ovaj ugao sa \( \phi_{\text{n.p.}} \), gde indeks *n.p.* znači *no precession* (bez precesije):

\[
\dot \phi_{\text{n.p.}} = \frac{d\phi_{\text{n.p.}}}{dt} = \frac{l_{/m}}{r^2}.
\]

---

Za slučaj kada je „element puta“:

\[
ds = \sqrt{dr^2 + r^2 d\phi^2} \, e^{-2 \frac{GM}{c^2 r}},
\]

odnosno

\[
ds^2 = (dr^2 + r^2 d\phi^2) \, e^{-4 \frac{GM}{c^2 r}},
\]

i kada je vreme:

\[
d\tau = dt \, e^{- \frac{GM}{c^2 r}},
\]

dobijamo:

\[
\frac{d\phi}{d\tau} = \frac{l_{/m}}{r^2} \, e^{4 \frac{GM}{c^2 r}},
\]

gde je \( \frac{l_{/m}}{r^2} = \frac{d\phi_{\text{n.p.}}}{dt} \), pa sledi:

\[
\frac{d\phi}{dt \, e^{- \frac{GM}{c^2 r}}}
= \frac{d\phi_{\text{n.p.}}}{dt} \, e^{4 \frac{GM}{c^2 r}},
\]

odnosno:

\[
d\phi = d\phi_{\text{n.p.}} \, e^{3 \frac{GM}{c^2 r}}.
\]

Otuda:

\[
\Delta \phi \approx \frac{3GM}{c^2}
\oint \frac{d\phi_{\text{n.p.}}}{r}
= \frac{6\pi GM}{c^2 a(1 - e^2)}.
\]

Za Merkur (\( a = 5{,}79 \times 10^{10} \, \text{m}, \; e = 0{,}2056 \)):

\[
\Delta \phi \approx 43 \, \text{lučne sekunde po veku}.
\]

