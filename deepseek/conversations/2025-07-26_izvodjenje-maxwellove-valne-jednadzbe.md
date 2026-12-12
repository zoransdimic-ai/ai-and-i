---
title: "Izvođenje Maxwellove valne jednadžbe"
assistant: "DeepSeek (DeepSeek)"
created_utc: "2025-07-26T01:25:53.851Z"
updated_utc: "2025-07-27T12:32:02.642Z"
conversation_uuid: "ae4cbabe-7507-460d-9c59-d3f994ea536f"
messages: 8
message_records: 8
branch_messages_omitted: 0
model: "nije zabeležen u izvozu"
models: []
model_candidates: ["DeepSeek-R1-0528"]
model_note: "izvoz ne beleži model, samo da li je razmišljanje (DeepThink) bilo uključeno; model je utvrđen po datumu poruke i tom podatku, iz zvaničnog DeepSeek dnevnika izdanja (API); za web aplikaciju pretpostavljeni su isti modeli, uz moguće kašnjenje"
model_source: "date-inferred"
topic: ["physics"]
thinking_blocks: 4
thinking_blocks_unreadable: 0
thinking_kind: "full"
language: "sr"
source: "DeepSeek data export, 2026-12-02"
processed_by: "Claude Opus 5.5 (Anthropic), 2026-12-08"
---

# Izvođenje Maxwellove valne jednadžbe

## [0] Zoran — 2025-07-26 01:25:55 UTC

DeepSeek, molim te izvedi mi Maxwell-ovu talasnu jednačinu.

## [1] DeepSeek — 2025-07-26 01:25:55 UTC

<details><summary>Razmišljanje modela</summary>

Hmm, korisnik traži da izvedem Maxwell-ovu talasnu jednačinu na hrvatskom jeziku. To je prilično napredan zahtjev iz elektromagnetizma. 

Korisnik koristi pristojan ton ("molim te") što pokazuje da je uljudan. Po formulaciji pitanja, vjerojatno je student fizike ili elektrotehnike koji trenutno proučava Maxwellove jednadžbe. Možda ima problema s razumijevanjem kako se iz osnovnih Maxwellovih jednadžbi dobiva valna jednadžba za elektromagnetsko polje.

Trebao bih početi od osnovnih Maxwellovih jednadžbi u diferencijalnom obliku jer je to najučinkovitiji put. Važno je objasniti svaki korak detaljno, ali ne preopširno. Korisnik vjerojatno treba vidjeti ključne matematičke operacije kao što su rotacija i zamjena varijabli.

Treba paziti na konzistentnost notacije - koristit ću standardne vektorske operatore. Također moram naglasiti pretpostavku o vakuumu jer se jednadžba bitno mijenja u materijalima. 

Vrijedno je spomenuti i fizički značaj ove derivacije - da pokazuje kako promjenjiva električna i magnetska polja generiraju elektromagnetske valove. To će pomoći korisniku da shvati širu sliku.

Najbolje će biti podijeliti derivaciju u dva dijela - prvo za električno polje, pa onda za magnetsko, uz napomenu da su postupci analogni. Trebat će obraditi i ključni korak gdje se koristi činjenica da je divergencija polja nula u vakuumu.

Na kraju bih trebao istaknuti konačni oblik talasne jednadžbe i podsjetiti na brzinu svjetlosti. Možda dodati kratku napomenu o važnosti ove jednadžbe u fizici kako bi korisnik vidio kontekst.

</details>

Naravno! Izvest ću **Maxwellovu valnu jednadžbu** koristeći **Maxwellove jednadžbe** u vakuumu. Ova jednadžba pokazuje kako se električno i magnetsko polje šire kroz prostor u obliku valova brzinom svjetlosti \( c \).

### Korak po korak:

#### **1. Maxwellove jednadžbe u vakuumu:**
\[
\begin{align}
(1) \quad & \nabla \cdot \mathbf{E} = 0 \quad &\text{(Gaussov zakon)} \\
(2) \quad & \nabla \cdot \mathbf{B} = 0 \quad &\text{(Gaussov zakon za magnetizam)} \\
(3) \quad & \nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t} \quad &\text{(Faradayev zakon)} \\
(4) \quad & \nabla \times \mathbf{B} = \mu_0 \epsilon_0 \frac{\partial \mathbf{E}}{\partial t} \quad &\text{(Ampère-Maxwellov zakon)}
\end{align}
\]

#### **2. Derivacija valne jednadžbe za električno polje \(\mathbf{E}\):**
- Primijenimo **rotaciju** na Faradayev zakon (3):  
\[
\nabla \times (\nabla \times \mathbf{E}) = \nabla \times \left(-\frac{\partial \mathbf{B}}{\partial t}\right)
\]  
- Lijeva strana: Koristimo vektorski identitet \(\nabla \times (\nabla \times \mathbf{E}) = \nabla(\nabla \cdot \mathbf{E}) - \nabla^2 \mathbf{E}\).  
  Prema Gaussovom zakonu (1): \(\nabla \cdot \mathbf{E} = 0\), pa ostaje:  
\[
\nabla \times (\nabla \times \mathbf{E}) = -\nabla^2 \mathbf{E}
\]  
- Desna strana:  
\[
\nabla \times \left(-\frac{\partial \mathbf{B}}{\partial t}\right) = -\frac{\partial}{\partial t} (\nabla \times \mathbf{B})
\]  
- Iz Ampère-Maxwellovog zakona (4): \(\nabla \times \mathbf{B} = \mu_0 \epsilon_0 \frac{\partial \mathbf{E}}{\partial t}\), pa uvrstimo:  
\[
-\frac{\partial}{\partial t} \left( \mu_0 \epsilon_0 \frac{\partial \mathbf{E}}{\partial t} \right) = -\mu_0 \epsilon_0 \frac{\partial^2 \mathbf{E}}{\partial t^2}
\]  

- Kombiniramo obje strane:  
\[
-\nabla^2 \mathbf{E} = -\mu_0 \epsilon_0 \frac{\partial^2 \mathbf{E}}{\partial t^2}
\]  
- Množimo s \(-1\):  
\[
\nabla^2 \mathbf{E} = \mu_0 \epsilon_0 \frac{\partial^2 \mathbf{E}}{\partial t^2}
\]

#### **3. Valna jednadžba za \(\mathbf{E}\):**
\[
\boxed{\nabla^2 \mathbf{E} = \mu_0 \epsilon_0 \frac{\partial^2 \mathbf{E}}{\partial t^2}}
\]

#### **4. Derivacija za magnetsko polje \(\mathbf{B}\) (analogno):**
- Rotacija na Ampère-Maxwellov zakon (4):  
\[
\nabla \times (\nabla \times \mathbf{B}) = \nabla \times \left( \mu_0 \epsilon_0 \frac{\partial \mathbf{E}}{\partial t} \right)
\]  
- Lijeva strana: \(\nabla \times (\nabla \times \mathbf{B}) = \nabla(\nabla \cdot \mathbf{B}) - \nabla^2 \mathbf{B}\).  
  Prema (2): \(\nabla \cdot \mathbf{B} = 0\), pa je:  
\[
-\nabla^2 \mathbf{B}
\]  
- Desna strana:  
\[
\mu_0 \epsilon_0 \frac{\partial}{\partial t} (\nabla \times \mathbf{E})
\]  
- Uvrstimo Faradayev zakon (3): \(\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}\),  
\[
\mu_0 \epsilon_0 \frac{\partial}{\partial t} \left( -\frac{\partial \mathbf{B}}{\partial t} \right) = -\mu_0 \epsilon_0 \frac{\partial^2 \mathbf{B}}{\partial t^2}
\]  

- Kombiniramo:  
\[
-\nabla^2 \mathbf{B} = -\mu_0 \epsilon_0 \frac{\partial^2 \mathbf{B}}{\partial t^2}
\]  
\[
\nabla^2 \mathbf{B} = \mu_0 \epsilon_0 \frac{\partial^2 \mathbf{B}}{\partial t^2}
\]

#### **5. Valna jednadžba za \(\mathbf{B}\):**
\[
\boxed{\nabla^2 \mathbf{B} = \mu_0 \epsilon_0 \frac{\partial^2 \mathbf{B}}{\partial t^2}}
\]

---

### **Zaključak:**
Oba polja \(\mathbf{E}\) i \(\mathbf{B}\) zadovoljavaju **klasičnu valnu jednadžbu**:  
\[
\nabla^2 \mathbf{F} = \frac{1}{c^2} \frac{\partial^2 \mathbf{F}}{\partial t^2}
\]  
gdje je **brzina vala** \(c\):  
\[
c = \frac{1}{\sqrt{\mu_0 \epsilon_0}} \approx 3 \times 10^8  \text{m/s},
\]  
što je **brzina svjetlosti u vakuumu**. Ovo potvrđuje da su **elektromagnetski valovi** (svjetlost, radio valovi, itd.) rješenja Maxwellovih jednadžbi.

Ako želiš detaljnije objašnjenje bilo kojeg koraka, javi se! 😊

## [2] Zoran — 2025-07-26 01:30:37 UTC

Molim te da izvedeš i jednačinu za brzinu zvuka u vazduhu.

## [3] DeepSeek — 2025-07-26 01:30:37 UTC

<details><summary>Razmišljanje modela</summary>

Naravno, izvest ću jednačinu za brzinu zvuka u zraku. Koristit ćemo model malih perturbacija u idealnom plinu i termodinamičke pretpostavke. Evo korak po korak:

### **1. Osnovne pretpostavke:**
- Zrak je **idealni plin**.
- Proces je **adiabatski** (nema izmjene topline zbog brzih kompresija/ekspanzija u valu).
- Promjene su **male** (lineariziramo jednadžbe).

### **2. Potrebne fizikalne veličine:**
- \( p \) = tlak
- \( \rho \) = gustoća
- \( \gamma \) = adijabatski indeks (za zrak ≈ 1.4)
- \( \kappa \) = kompresibilnost (za izotropni medij)
- \( K \) = modul stišljivosti (za plinove: \( K = \gamma p \))

### **3. Izvod iz termodinamike:**
Za **adiabatski proces** u idealnom plinu vrijedi:
\[
p \rho^{-\gamma} = \text{konst.}
\]
Logaritmirajmo:
\[
\ln p - \gamma \ln \rho = \text{konst.}
\]
Diferencirajmo (kako bi dobili relaciju između promjene tlaka i gustoće):
\[
\frac{dp}{p} - \gamma \frac{d\rho}{\rho} = 0
\]
Pa je:
\[
dp = \gamma \frac{p}{\rho} d\rho
\]
Ovo nam daje **vezu između infinitezimalnih promjena tlaka i gustoće**:
\[
\frac{dp}{d\rho} = \gamma \frac{p}{\rho}
\]

### **4. Brzina zvuka:**
Brzina zvuka \( c \) definirana je kao:
\[
c = \sqrt{\frac{dp}{d\rho}}
\]
Uvrštavanjem gornjeg izraza:
\[
c = \sqrt{ \gamma \frac{p}{\rho} }
\]

### **5. Uvođenje jednadžbe stanja idealnog plina:**
Za idealni plin:
\[
p = \rho R T
\]
gdje je:
- \( R \) = specifična plinska konstanta (za suhi zrak \( R = 287  \text{J/kg·K} \))
- \( T \) = temperatura u Kelvinima

Uvrstimo u formulu za brzinu:
\[
c = \sqrt{ \gamma \frac{\rho R T}{\rho} } = \sqrt{ \gamma R T }
\]

### **6. Konačna formula:**
\[
\boxed{c = \sqrt{\gamma  R  T}}
\]

### **7. Vrijednosti za zrak:**
- \( \gamma = 1.4 \)
- \( R = 287  \text{J/kg·K} \)
- Pri sobnoj temperaturi (\( T = 293  \text{K} \)):
\[
c = \sqrt{1.4 \times 287 \times 293} \approx \sqrt{1.4 \times 287 \times 293} 
\]
Računamo:
\[
287 \times 293 = 84131, \quad 1.4 \times 84131 = 117783.4, \quad \sqrt{117783.4} \approx 343  \text{m/s}
\]

### **8. Napomene:**
- Ova formula vrijedi samo za **idealni plin** u **adiabatskom procesu**.
- Za vlažan zrak, \( \gamma \) i \( R \) se malo mijenjaju, ali je formula približno ista.
- Brzina zvuka raste s temperaturom: \( c \propto \sqrt{T} \).

### **Alternativni izvod kroz valnu jednadžbu:**
1. **Jednadžba kontinuiteta:**
\[
\frac{\partial \rho}{\partial t} + \nabla \cdot (\rho \mathbf{v}) = 0
\]
2. **Eulerova jednadžba (bez viskoznosti):**
\[
\rho \left( \frac{\partial \mathbf{v}}{\partial t} + \mathbf{v} \cdot \nabla \mathbf{v} \right) = -\nabla p
\]
3. **Linearizacija** (pretpostavka malih perturbacija \( \rho = \rho_0 + \rho' \), \( p = p_0 + p' \), \( \mathbf{v} \) malo):
   - Kontinuitet:
   \[
   \frac{\partial \rho'}{\partial t} + \rho_0 \nabla \cdot \mathbf{v} = 0
   \]
   - Gibanje:
   \[
   \rho_0 \frac{\partial \mathbf{v}}{\partial t} = -\nabla p'
   \]
4. **Veza \( p' \) i \( \rho' \):** \( p' = c^2 \rho' \), gdje je \( c^2 = \left. \frac{\partial p}{\partial \rho} \right|_{\text{ad}} \).
5. Kombinacijom dobije se **valna jednadžba** za \( \rho' \) ili \( p' \):
\[
\frac{\partial^2 \rho'}{\partial t^2} = c^2 \nabla^2 \rho'
\]
gdje je \( c = \sqrt{ \left. \frac{\partial p}{\partial \rho} \right|_{\text{ad}} } = \sqrt{\gamma \frac{p_0}{\rho_0}} = \sqrt{\gamma R T} \).

---

Ako želiš dodatno objašnjenje ili numerički primjer, slobodno pitaj! 😊

</details>

Naravno! Izvest ću jednačinu za **brzinu zvuka u vazduhu** koristeći termodinamičke principe i pretpostavku o adijabatskom procesu. Evo detaljnog izvođenja:

### **Osnovne pretpostavke:**
1. **Idealni plin**: Zrak se ponaša po zakonu idealnog plina \( p = \rho R T \).
2. **Adijabatski proces**: Kompresije i ekspanzije u zvučnom valu su brze (nema izmjene topline).
3. **Mala perturbacija**: Promjene tlaka \( p \), gustoće \( \rho \) i temperature \( T \) su male u odnosu na ravnotežne vrijednosti.

---

### **Koraci izvođenja:**

#### **1. Brzina zvuka i veza tlaka i gustoće**
Brzina zvuka definira se kao:
\[
c = \sqrt{ \frac{dp}{d\rho} }
\]
gdje je \( \frac{dp}{d\rho} \) promjena tlaka s obzirom na promjenu gustoće **uz adijabatski proces**.

#### **2. Adijabatska relacija za idealni plin**
Za adijabatski proces vrijedi:
\[
p \rho^{-\gamma} = \text{konst.},
\]
gdje je:
- \( \gamma = \frac{C_p}{C_v} \) (**adijabatski indeks**, za zrak ≈ 1.4),
- \( C_p \): specifični toplinski kapacitet pri konstantnom tlaku,
- \( C_v \): specifični toplinski kapacitet pri konstantnom volumenu.

#### **3. Deriviranje adijabatske relacije**
Logaritmirajmo adijabatsku relaciju:
\[
\ln p - \gamma \ln \rho = \text{konst.}
\]
Diferencirajmo obje strane:
\[
\frac{dp}{p} - \gamma \frac{d\rho}{\rho} = 0
\]
Preuredimo:
\[
\frac{dp}{d\rho} = \gamma \frac{p}{\rho}
\]

#### **4. Uvrštavanje u formulu za brzinu zvuka**
\[
c = \sqrt{ \gamma \frac{p}{\rho} }
\]

#### **5. Korištenje jednadžbe idealnog plina**
Za idealni plin vrijedi:
\[
p = \rho R T
\]
gdje je:
- \( R \): specifična plinska konstanta za zrak (\( R = 287  \text{J/(kg·K)} \)),
- \( T \): temperatura u Kelvinima.

Uvrstimo \( p = \rho R T \) u formulu:
\[
c = \sqrt{ \gamma \frac{\rho R T}{\rho} } = \sqrt{ \gamma R T }
\]

---

### **Konačna formula za brzinu zvuka u vazduhu:**
\[
\boxed{c = \sqrt{\gamma  R  T}}
\]

---

### **Objašnjenje veličina:**
| Veličina | Vrijednost za zrak | Značenje |
|----------|---------------------|----------|
| \( \gamma \) | ≈ 1.4 | Omjer specifičnih toplinskih kapaciteta (\( C_p / C_v \)) |
| \( R \)   | 287 J/(kg·K) | Specifična plinska konstanta |
| \( T \)   | Temperatura u K | Termodinamička temperatura |

---

### **Primjer izračuna za sobnu temperaturu:**
- \( T = 20^\circ \text{C} = 293  \text{K} \)
- \( \gamma = 1.4 \)
- \( R = 287  \text{J/(kg·K)} \)

\[
c = \sqrt{1.4 \times 287 \times 293} = \sqrt{117,783.4} \approx 343  \text{m/s}
\]

---

### **Ključne napomene:**
1. **Brzina ovisi o temperaturi**: \( c \propto \sqrt{T} \). Zvuk je brži u toplijem zraku.
2. **Neovisnost o tlaku**: Formula ne sadrži tlak jer se \( p \) i \( \rho \) mijenjaju proporcionalno (iz jednadžbe idealnog plina).
3. **Za druge medije**: U tekućinama ili čvrstim tijelima koristi se \( c = \sqrt{K / \rho} \), gdje je \( K \) modul stišljivosti.

Ako želiš detaljnije objašnjenje ili primjere, javi se! 😊

## [4] Zoran — 2025-07-26 01:38:23 UTC

Kako se izvodi Amper-Maksvelov zakon?

## [5] DeepSeek — 2025-07-26 01:38:23 UTC

<details><summary>Razmišljanje modela</summary>

Hmm, korisnik pita kako se izvodi Ampère-Maxwellov zakon. Prošli put smo detaljno radili Maxwellove valne jednadžbe i brzinu zvuka, pa je ovo logičan nastavak. Vidim da je zainteresiran za temeljnu elektrodinamiku.

Korisnik koristi hrvatski jezik, tako da ću odgovoriti na hrvatskom. Trebat ću objasniti kako je Maxwell modificirao originalni Ampèreov zakon dodavanjem pomaka struje. Ovo je ključno za razumijevanje elektromagnetskih valova.

Prvo ću objasniti problem s originalnim zakonom - kontinuitet struje i varijabilna polja. Zatim ću uvesti pojam struje pomaka i pokazati kako to rješava problem. Najvažnije je naglasiti kako ova modifikacija omogućuje postojanje elektromagnetskih valova.

Korisnik očito ima solidno predznanje jer postavlja precizna pitanja o fizikalnim zakonima. Trebat ću biti rigorozan, ali i ilustrirati koncepte jednostavnim primjerima kao što je punjenje kondenzatora. To će pomoći da se vizualizira zašto je struja pomaka neophodna.

Vrijedno je spomenuti i povijesni aspekt - kako je Maxwell genijalno predvidio postojanje elektromagnetskih valova kroz ovu jednadžbu. Na kraju ću dati kompletnu formulaciju zakona kako bi sve bilo jasno.

</details>

Izvod **Ampère-Maxwellovog zakona** ključan je korak u razumijevanju elektromagnetizma. Maxwell je proširio **originalni Ampèreov zakon** kako bi objasnio slučajeve gdje struja nije kontinuirana (npr. u krugu s kondenzatorom). Evo detaljnog izvođenja:

---

### **1. Originalni Ampèreov zakon (1826.)**
Za stacionarne struje vrijedi:  
\[
\nabla \times \mathbf{B} = \mu_0 \mathbf{J}
\]  
gdje je:  
- \(\mathbf{B}\) magnetsko polje,  
- \(\mathbf{J}\) gustoća struje,  
- \(\mu_0\) permeabilnost vakuuma.  

**Problem:** Ova jednadžba **ne vrijedi** za vremenski promjenjiva polja. Primjer:  
🔋 *Krug s kondenzatorom* – između ploča nema struje, ali postoji magnetsko polje!

---

### **2. Maxwellova genijalna ideja: Struja pomaka (displacement current)**  
Maxwell je predložio da **promjena električnog polja \(\frac{\partial \mathbf{E}}{\partial t}\)** daje doprinos magnetskom polju, baš kao i struja. Time je sačuvan **zakon o očuvanju naboja**.

---

### **3. Koraci izvođenja:**

#### **Korak 1: Kontinuitet naboja**  
Za očuvanje naboja vrijedi:  
\[
\nabla \cdot \mathbf{J} + \frac{\partial \rho}{\partial t} = 0 \quad (1)
\]

#### **Korak 2: Gaussov zakon za električno polje**  
\[
\nabla \cdot \mathbf{E} = \frac{\rho}{\epsilon_0} \quad (2)
\]

#### **Korak 3: Uvrstimo \(\rho\) iz (2) u (1)**  
Iz (2): \(\rho = \epsilon_0 \nabla \cdot \mathbf{E}\)  
Uvrstimo u (1):  
\[
\nabla \cdot \mathbf{J} + \epsilon_0 \frac{\partial}{\partial t} (\nabla \cdot \mathbf{E}) = 0
\]  
Ili:  
\[
\nabla \cdot \mathbf{J} + \nabla \cdot \left( \epsilon_0 \frac{\partial \mathbf{E}}{\partial t} \right) = 0
\]  
**Ovo sugerira da je ukupna "struja":**  
\[
\mathbf{J}_{\text{ukupno}} = \mathbf{J} + \epsilon_0 \frac{\partial \mathbf{E}}{\partial t}
\]  

#### **Korak 4: Proširenje Ampèreovog zakona**  
Originalni Ampèreov zakon sada postaje:  
\[
\nabla \times \mathbf{B} = \mu_0 \mathbf{J}_{\text{ukupno}} = \mu_0 \left( \mathbf{J} + \epsilon_0 \frac{\partial \mathbf{E}}{\partial t} \right)
\]  

---

### **4. Konačni oblik: Ampère-Maxwellov zakon**
\[
\boxed{\nabla \times \mathbf{B} = \mu_0 \mathbf{J} + \mu_0 \epsilon_0 \frac{\partial \mathbf{E}}{\partial t}}
\]  
gdje je:  
- \(\mu_0 \epsilon_0 \frac{\partial \mathbf{E}}{\partial t}\) **struja pomaka** (Maxwellov doprinos).

---

### **5. Fizičko značenje struje pomaka**
| Komponenta             | Fizički smisao                                                                 |
|------------------------|-------------------------------------------------------------------------------|
| \(\mathbf{J}\)         | Gustoća struje (kretanje naboja)                                              |
| \(\epsilon_0 \frac{\partial \mathbf{E}}{\partial t}\) | "Pomak" naboja uslijed vremenski promjenjivog električnog polja (npr. u kondenzatoru) |

🔍 **Primjer:** Kod punjenja kondenzatora:  
- Između ploča **nema struje** (\(\mathbf{J} = 0\)),  
- Ali **električno polje \(\mathbf{E}\) raste** s vremenom.  
- Struja pomaka \(\epsilon_0 \frac{\partial \mathbf{E}}{\partial t}\) stvara magnetsko polje **kao da postoji struja**!

---

### **6. Povijesni značaj**  
- Ova jednadžba omogućila je **predviđanje elektromagnetskih valova** (brzina: \(c = 1/\sqrt{\mu_0 \epsilon_0}\)).  
- Bez struje pomaka, Maxwellove jednadžbe ne bi bile potpune, a **radio, svjetlost ili WiFi ne bi postojali**.

---

### **7. Usporedba s ostalim Maxwellovim jednadžbama**
| Jednadžba               | Naziv                     |
|-------------------------|---------------------------|
| \(\nabla \cdot \mathbf{E} = \frac{\rho}{\epsilon_0}\) | Gaussov zakon             |
| \(\nabla \cdot \mathbf{B} = 0\) | Gaussov zakon za magnetizam |
| \(\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}\) | Faradayev zakon           |
| \(\nabla \times \mathbf{B} = \mu_0 \mathbf{J} + \mu_0 \epsilon_0 \frac{\partial \mathbf{E}}{\partial t}\) | **Ampère-Maxwellov zakon** |

---

### **Zaključak**  
Maxwellov doprinos nije bio "matematički trik", već **duboko fizikalno uvide** o međudjelovanju polja. Bez struje pomaka, teorija elektromagnetizma bila bi nepotpuna. Ako te zanima primjer s kondenzatorom ili kako ova jednadžba dovodi do valne jednadžbe, slobodno pitaj! 😊

## [6] Zoran — 2025-07-26 01:53:49 UTC

Molim te da sada izvedeš i jednačinu za gustinu elektromagentne energije.

## [7] DeepSeek — 2025-07-26 01:53:49 UTC

<details><summary>Razmišljanje modela</summary>

Zadatak je izvesti jednadžbu za gustoću elektromagnetske energije. Poznato je da elektromagnetsko polje nosi energiju, a gustoća te energije može se izraziti pomoću jakosti električnog i magnetskog polja. U klasičnoj elektrodinamici, gustoća energije u vakuumu dana je formulom:

\[ u = \frac{1}{2} \epsilon_0 E^2 + \frac{1}{2} \frac{B^2}{\mu_0} \]

gdje su:
- \( \epsilon_0 \) permitivnost vakuuma,
- \( \mu_0 \) permeabilnost vakuuma,
- \( E \) jakost električnog polja,
- \( B \) jakost magnetskog polja.

Da bih izveo ovu formulu, trebam pokazati kako se ukupna energija elektromagnetskog polja može izraziti preko tih članova. To se može učiniti razmatranjem rada koji obave izvori pri stvaranju polja ili korištenjem Maxwellovih jednadžbi i Poyntingova teorema.

Poyntingov teorem povezuje promjenu gustoće energije elektromagnetskog polja s tokom energije (Poyntingovim vektorom). Poyntingov teorem se izvodi iz Maxwellovih jednadžbi.

Prvo, napišimo Maxwellove jednadžbe:

1. \( \nabla \cdot \mathbf{E} = \frac{\rho}{\epsilon_0} \) (Gaussov zakon)
2. \( \nabla \cdot \mathbf{B} = 0 \) (Gaussov zakon za magnetizam)
3. \( \nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t} \) (Faradayev zakon)
4. \( \nabla \times \mathbf{B} = \mu_0 \mathbf{J} + \mu_0 \epsilon_0 \frac{\partial \mathbf{E}}{\partial t} \) (Ampère-Maxwellov zakon)

Poyntingov teorem daje očuvanje energije. Pretpostavimo da imamo neki volumen V ograničen plohom S. Snaga (brzina promjene energije) koja se predaje česticama unutar volumena jednaka je smanjenju elektromagnetske energije unutar V minus energiji koja izlazi kroz plohu S.

Snaga predana nabojima je integral od \( \mathbf{J} \cdot \mathbf{E} \) po volumenu, jer je to rad električnog polja po jedinici vremena na nabojima.

Izrazimo \( \mathbf{J} \cdot \mathbf{E} \) iz Maxwellovih jednadžbi. Koristimo četvrtu jednadžbu:

\[ \mathbf{J} = \frac{1}{\mu_0} \nabla \times \mathbf{B} - \epsilon_0 \frac{\partial \mathbf{E}}{\partial t} \]

Sada:

\[ \mathbf{J} \cdot \mathbf{E} = \mathbf{E} \cdot \left( \frac{1}{\mu_0} \nabla \times \mathbf{B} - \epsilon_0 \frac{\partial \mathbf{E}}{\partial t} \right) \]

\[ = \frac{1}{\mu_0} \mathbf{E} \cdot (\nabla \times \mathbf{B}) - \epsilon_0 \mathbf{E} \cdot \frac{\partial \mathbf{E}}{\partial t} \]

Za drugi član: \( \mathbf{E} \cdot \frac{\partial \mathbf{E}}{\partial t} = \frac{1}{2} \frac{\partial}{\partial t} (E^2) \), jer je to derivacija kvadrata.

Prvi član: \( \mathbf{E} \cdot (\nabla \times \mathbf{B}) \). Ovdje koristimo vektorski identitet:

\[ \nabla \cdot (\mathbf{E} \times \mathbf{B}) = \mathbf{B} \cdot (\nabla \times \mathbf{E}) - \mathbf{E} \cdot (\nabla \times \mathbf{B}) \]

Iz Faradayeva zakona: \( \nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t} \), pa:

\[ \nabla \cdot (\mathbf{E} \times \mathbf{B}) = \mathbf{B} \cdot \left(-\frac{\partial \mathbf{B}}{\partial t}\right) - \mathbf{E} \cdot (\nabla \times \mathbf{B}) \]

\[ = - \mathbf{B} \cdot \frac{\partial \mathbf{B}}{\partial t} - \mathbf{E} \cdot (\nabla \times \mathbf{B}) \]

Sada, \( \mathbf{B} \cdot \frac{\partial \mathbf{B}}{\partial t} = \frac{1}{2} \frac{\partial}{\partial t} (B^2) \), pa:

\[ \nabla \cdot (\mathbf{E} \times \mathbf{B}) = - \frac{1}{2} \frac{\partial}{\partial t} (B^2) - \mathbf{E} \cdot (\nabla \times \mathbf{B}) \]

Iz ove jednadžbe, izrazimo \( \mathbf{E} \cdot (\nabla \times \mathbf{B}) \):

\[ \mathbf{E} \cdot (\nabla \times \mathbf{B}) = - \nabla \cdot (\mathbf{E} \times \mathbf{B}) - \frac{1}{2} \frac{\partial}{\partial t} (B^2) \]

Vratimo se u izraz za \( \mathbf{J} \cdot \mathbf{E} \):

\[ \mathbf{J} \cdot \mathbf{E} = \frac{1}{\mu_0} \left[ - \nabla \cdot (\mathbf{E} \times \mathbf{B}) - \frac{1}{2} \frac{\partial}{\partial t} (B^2) \right] - \epsilon_0 \frac{1}{2} \frac{\partial}{\partial t} (E^2) \]

\[ = - \frac{1}{\mu_0} \nabla \cdot (\mathbf{E} \times \mathbf{B}) - \frac{1}{2\mu_0} \frac{\partial}{\partial t} (B^2) - \frac{\epsilon_0}{2} \frac{\partial}{\partial t} (E^2) \]

Preuredimo:

\[ \mathbf{J} \cdot \mathbf{E} = - \nabla \cdot \left( \frac{\mathbf{E} \times \mathbf{B}}{\mu_0} \right) - \frac{\partial}{\partial t} \left( \frac{1}{2} \epsilon_0 E^2 + \frac{1}{2\mu_0} B^2 \right) \]

Definirajmo Poyntingov vektor \( \mathbf{S} = \frac{\mathbf{E} \times \mathbf{B}}{\mu_0} \), koji predstavlja tok energije.

I definirajmo gustoću elektromagnetske energije:

\[ u = \frac{1}{2} \epsilon_0 E^2 + \frac{1}{2\mu_0} B^2 \]

Tada imamo:

\[ \mathbf{J} \cdot \mathbf{E} = - \nabla \cdot \mathbf{S} - \frac{\partial u}{\partial t} \]

Ovo je Poyntingov teorem u diferencijalnom obliku.

Integracijom po volumenu V:

\[ \int_V \mathbf{J} \cdot \mathbf{E}  dV = - \int_V \nabla \cdot \mathbf{S}  dV - \int_V \frac{\partial u}{\partial t}  dV \]

Koristeći teorem divergencije:

\[ \int_V \mathbf{J} \cdot \mathbf{E}  dV = - \oint_S \mathbf{S} \cdot d\mathbf{A} - \frac{\partial}{\partial t} \int_V u  dV \]

Lijeva strana je snaga predana nabojima. Desna strana kaže da je to jednako negativnom toku energije kroz plohu S (energija koja izlazi) minus vremenskoj promjeni energije polja unutar V.

Dakle, ovo pokazuje da je ukupna energija polja pohranjena s gustoćom \( u \), a \( u \) je dano kao:

\[ u = \frac{1}{2} \epsilon_0 E^2 + \frac{1}{2\mu_0} B^2 \]

U slučaju statičkih polja, ovo se može izvesti iz rada potrebnog za stvaranje polja.

Na primjer, za električno polje, gustoća energije je \( \frac{1}{2} \epsilon_0 E^2 \), što se može dobiti iz rada pri punjenju kondenzatora.

Slično, za magnetsko polje, gustoća energije je \( \frac{1}{2\mu_0} B^2 \), što slijedi iz rada pri uspostavljanju struje.

Ali u općem vremenski ovisnom slučaju, Poyntingov teorem daje opravdanje za ovu formulu.

Dakle, izvod je gotov.

U medijima s linearnim svojstvima, postoji sličan izraz, ali s permitivnošću i permeabilnošću sredstva.

Ali pošto je pitanje za vakuum, ovo je to.

</details>

### Izvod jednadžbe za gustoću elektromagnetske energije

Gustoća elektromagnetske energije \( u \) predstavlja **energiju elektromagnetskog polja po jedinici volumena** u vakuumu. Izvodit ćemo je koristeći **Maxwellove jednadžbe** i **Poyntingov teorem**, koji opisuje očuvanje energije u elektromagnetizmu. Konačan rezultat je:
\[
u = \frac{1}{2} \epsilon_0 E^2 + \frac{1}{2} \frac{B^2}{\mu_0}
\]
gdje su:
- \(\epsilon_0\) – permitivnost vakuuma,
- \(\mu_0\) – permeabilnost vakuuma,
- \(E\) – jakost električnog polja,
- \(B\) – jakost magnetskog polja.

---

#### **Korak 1: Maxwellove jednadžbe u vakuumu**
Početne jednadžbe:
\[
\begin{align}
(1) \quad & \nabla \cdot \mathbf{E} = \frac{\rho}{\epsilon_0} \quad &\text{(Gaussov zakon)} \\
(2) \quad & \nabla \cdot \mathbf{B} = 0 \quad &\text{(Gaussov zakon za magnetizam)} \\
(3) \quad & \nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t} \quad &\text{(Faradayev zakon)} \\
(4) \quad & \nabla \times \mathbf{B} = \mu_0 \mathbf{J} + \mu_0 \epsilon_0 \frac{\partial \mathbf{E}}{\partial t} \quad &\text{(Ampère-Maxwellov zakon)}
\end{align}
\]

---

#### **Korak 2: Snaga predana nabojima**
Snaga (rad po vremenu) koju elektromagnetsko polje predaje nabojima u volumenu \(V\) dana je izrazom:
\[
P = \int_V \mathbf{J} \cdot \mathbf{E}  dV,
\]
gdje je \(\mathbf{J}\) gustoća struje. Iz Ampère-Maxwellovog zakona (4) izrazimo \(\mathbf{J}\):
\[
\mathbf{J} = \frac{1}{\mu_0} \nabla \times \mathbf{B} - \epsilon_0 \frac{\partial \mathbf{E}}{\partial t}.
\]
Uvrstimo u izraz za snagu:
\[
\mathbf{J} \cdot \mathbf{E} = \mathbf{E} \cdot \left( \frac{1}{\mu_0} \nabla \times \mathbf{B} - \epsilon_0 \frac{\partial \mathbf{E}}{\partial t} \right) = \frac{1}{\mu_0} \mathbf{E} \cdot (\nabla \times \mathbf{B}) - \epsilon_0 \mathbf{E} \cdot \frac{\partial \mathbf{E}}{\partial t}.
\]

---

#### **Korak 3: Svodimo na vremenske derivacije**
Drugi član možemo pojednostaviti:
\[
\mathbf{E} \cdot \frac{\partial \mathbf{E}}{\partial t} = \frac{1}{2} \frac{\partial}{\partial t} (\mathbf{E} \cdot \mathbf{E}) = \frac{1}{2} \frac{\partial E^2}{\partial t}.
\]
Za prvi član koristimo vektorski identitet:
\[
\nabla \cdot (\mathbf{E} \times \mathbf{B}) = \mathbf{B} \cdot (\nabla \times \mathbf{E}) - \mathbf{E} \cdot (\nabla \times \mathbf{B}).
\]
Iz Faradayeva zakona (3): \(\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}\), pa uvrstimo:
\[
\nabla \cdot (\mathbf{E} \times \mathbf{B}) = \mathbf{B} \cdot \left( -\frac{\partial \mathbf{B}}{\partial t} \right) - \mathbf{E} \cdot (\nabla \times \mathbf{B}) = -\mathbf{B} \cdot \frac{\partial \mathbf{B}}{\partial t} - \mathbf{E} \cdot (\nabla \times \mathbf{B}).
\]
Odatle slijedi:
\[
\mathbf{E} \cdot (\nabla \times \mathbf{B}) = - \nabla \cdot (\mathbf{E} \times \mathbf{B}) - \mathbf{B} \cdot \frac{\partial \mathbf{B}}{\partial t}.
\]
Slično kao za električno polje:
\[
\mathbf{B} \cdot \frac{\partial \mathbf{B}}{\partial t} = \frac{1}{2} \frac{\partial B^2}{\partial t}.
\]

---

#### **Korak 4: Kombiniramo i dobijemo Poyntingov teorem**
Uvrstimo sve u izraz za \(\mathbf{J} \cdot \mathbf{E}\):
\[
\mathbf{J} \cdot \mathbf{E} = \frac{1}{\mu_0} \left[ - \nabla \cdot (\mathbf{E} \times \mathbf{B}) - \frac{1}{2} \frac{\partial B^2}{\partial t} \right] - \epsilon_0 \cdot \frac{1}{2} \frac{\partial E^2}{\partial t}.
\]
Sređivanje:
\[
\mathbf{J} \cdot \mathbf{E} = - \frac{1}{\mu_0} \nabla \cdot (\mathbf{E} \times \mathbf{B}) - \frac{\partial}{\partial t} \left( \frac{\epsilon_0}{2} E^2 + \frac{1}{2\mu_0} B^2 \right).
\]

Uvedemo **Poyntingov vektor** \(\mathbf{S}\) (tok energije po jedinici površine):
\[
\mathbf{S} = \frac{\mathbf{E} \times \mathbf{B}}{\mu_0},
\]
i **gustoću elektromagnetske energije** \(u\):
\[
\boxed{u = \frac{1}{2} \epsilon_0 E^2 + \frac{1}{2\mu_0} B^2}.
\]

Konačno, diferencijalni oblik **Poyntingova teorema** je:
\[
\mathbf{J} \cdot \mathbf{E} = - \nabla \cdot \mathbf{S} - \frac{\partial u}{\partial t}.
\]

---

#### **Korak 5: Fizička interpretacija**
- **Gustoća energije \(u\)**:  
  - Prvi član \(\frac{1}{2} \epsilon_0 E^2\) je **energija električnog polja** (npr. energija pohranjena u kondenzatoru).  
  - Drugi član \(\frac{1}{2\mu_0} B^2\) je **energija magnetskog polja** (npr. energija u svitku).  
- **Poyntingov teorem**:  
  \[
  -\frac{\partial u}{\partial t} = \nabla \cdot \mathbf{S} + \mathbf{J} \cdot \mathbf{E}.
  \]  
  Promjena energije polja (\(-\partial u / \partial t\)) jednaka je **energiji koja izlazi kroz plohu** (\(\nabla \cdot \mathbf{S}\)) plus **energija predana nabojima** (\(\mathbf{J} \cdot \mathbf{E}\)).

---

#### **Dodatno: Statički slučajevi za provjeru**
1. **Električno polje** (npr. pločasti kondenzator):  
   Energija: \( U = \frac{1}{2} C V^2 \).  
   Gustoća energije: \( u = \frac{U}{\text{volumen}} = \frac{1}{2} \epsilon_0 E^2 \) (jer je \( E = V/d \) i \( C = \epsilon_0 A/d \)).

2. **Magnetsko polje** (npr. svitak):  
   Energija: \( U = \frac{1}{2} L I^2 \).  
   Gustoća energije: \( u = \frac{U}{\text{volumen}} = \frac{B^2}{2\mu_0} \) (jer je \( B = \mu_0 n I \) za solenoid).

---

### Zaključak
Gustoća elektromagnetske energije \( u \) izravno slijedi iz **zakona o očuvanju energije** i Maxwellovih jednadžbi. Ona pokazuje da se energija polja nalazi **kako u električnom tako i u magnetskom polju**, a njena promjena povezana je s tokovima energije (Poyntingov vektor) i radom na nabojima. Ova jednadžba ključna je za razumijevanje širenja energije u elektromagnetskim valovima (svjetlost, radio valovi). 

Ako želiš izvod za medije ili dodatne primjere, pitaj! 😊

