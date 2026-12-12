---
title: "Quantum Mechanics Derivation of E=hν"
assistant: "DeepSeek (DeepSeek)"
created_utc: "2025-03-15T17:45:57.274Z"
updated_utc: "2025-03-15T17:47:19.451Z"
conversation_uuid: "9b702490-cce8-4424-964a-b83b4a979b06"
messages: 2
message_records: 2
branch_messages_omitted: 0
model: "nije zabeležen u izvozu"
models: []
model_candidates: ["DeepSeek-R1"]
model_note: "izvoz ne beleži model, samo da li je razmišljanje (DeepThink) bilo uključeno; model je utvrđen po datumu poruke i tom podatku, iz zvaničnog DeepSeek dnevnika izdanja (API); za web aplikaciju pretpostavljeni su isti modeli, uz moguće kašnjenje"
model_source: "date-inferred"
topic: ["physics"]
thinking_blocks: 1
thinking_blocks_unreadable: 0
thinking_kind: "full"
language: "en"
source: "DeepSeek data export, 2026-12-02"
processed_by: "Claude Opus 5.5 (Anthropic), 2026-12-08"
---

# Quantum Mechanics Derivation of E=hν

## [0] Zoran — 2025-03-15 17:45:57 UTC

How does quantum mechanics derives the empirically determined law $E=h\nu$, that is, $ET=h$ (determined by Robert Andrews Millikan) from wave-particle duality?

## [1] DeepSeek — 2025-03-15 17:45:57 UTC

<details><summary>Razmišljanje modela</summary>

Okay, so I need to figure out how quantum mechanics derives the equation E = hν, which relates energy to frequency, starting from the concept of wave-particle duality. Hmm, let me start by recalling what I know about wave-particle duality. 

From my studies, I remember that particles like electrons exhibit both wave-like and particle-like properties. This duality is a fundamental aspect of quantum mechanics. The equation E = hν was proposed by Einstein in the context of the photoelectric effect, where he treated light as consisting of particles (photons) each with energy proportional to their frequency. But Millikan's work was more about experimentally verifying this relation, right? So maybe the question is about how quantum mechanics connects the particle aspect (energy E) with the wave aspect (frequency ν) using wave-particle duality.

First, let's recall that in classical physics, the energy of a wave is related to its amplitude, not its frequency. But in quantum mechanics, energy is quantized and related to frequency. So perhaps this comes from the wavefunction description of particles. 

In quantum mechanics, particles are described by wavefunctions, which are solutions to the Schrödinger equation. The Schrödinger equation incorporates wave-like behavior. For a free particle, the wavefunction can be written as a plane wave: Ψ(x,t) = A exp[i(kx - ωt)], where k is the wave number and ω is the angular frequency. 

Now, the de Broglie hypothesis states that particles have wavelengths associated with their momentum, given by λ = h/p. So, wave number k = 2π/λ = 2πp/h = p/ħ, where ħ is the reduced Planck's constant. 

Similarly, the energy of a photon is E = hν = ħω, since ω = 2πν. So, here we have E = ħω. But how does this come from the wave-particle duality?

Wait, maybe if we consider the wavefunction's time dependence. The time part of the wavefunction is exp(-iωt), and if we apply the energy operator (which is the Hamiltonian) to the wavefunction, we should get the energy. The Hamiltonian operator in quantum mechanics is iħ ∂/∂t. Let me check that. 

If we apply the time derivative to the wavefunction: 

∂Ψ/∂t = -iω A exp[i(kx - ωt)] = -iω Ψ

Then multiplying by iħ:

iħ ∂Ψ/∂t = ħω Ψ

So, the eigenvalue here is ħω, which is equal to E. So this gives E = ħω = hν, since ω = 2πν and ħ = h/(2π). Therefore, E = hν. 

So this derivation comes from applying the energy operator to the wavefunction of a free particle (which is a plane wave), and the eigenvalue gives the energy in terms of the frequency. That connects the particle's energy (E) with the wave's frequency (ν) via Planck's constant. 

But wait, does this apply only to photons or to any particle? Because in the photoelectric effect, Einstein used this relation for photons. But de Broglie extended the wave-particle duality to all matter, right? So in quantum mechanics, even particles like electrons have wave-like properties, and their energy is related to the frequency of their wavefunction. 

But how does wave-particle duality specifically lead to E = hν? Let's think. Wave-particle duality suggests that entities can exhibit both wave and particle characteristics. For a particle, the particle aspect gives us energy and momentum, while the wave aspect gives us frequency and wavelength. The de Broglie relations connect the particle properties (E, p) with the wave properties (ν, λ):

E = hν (energy-frequency relation)
p = h/λ (momentum-wavelength relation)

But how are these derived from the principles of quantum mechanics, rather than being postulated? 

In the case of the Schrödinger equation, the relation E = ħω comes out naturally when considering the plane wave solutions. For a non-relativistic free particle, the Schrödinger equation is:

- (ħ²/(2m)) ∇²Ψ = iħ ∂Ψ/∂t

If we substitute the plane wave solution Ψ = exp[i(kx - ωt)], we get:

(ħ² k²)/(2m) Ψ = ħ ω Ψ

Which implies that:

(ħ k²)/(2m) = ω

But also, the momentum p = ħ k, so substituting k = p/ħ:

(p²)/(2m ħ) = ω

But the kinetic energy E = p²/(2m), so substituting:

E/ħ = ω → E = ħ ω = h ν

Ah, there we go. So by plugging the plane wave solution into the Schrödinger equation, we recover the relation E = hν. Therefore, quantum mechanics, through the Schrödinger equation and the wave-like solutions for particles, inherently contains the energy-frequency relation. 

But wait, in the case of a free particle, the energy is purely kinetic, so E = p²/(2m). But in the photoelectric effect, the energy is the energy of a photon, which is E = hν. However, in the derivation above, we derived E = hν for a non-relativistic massive particle. But photons are massless and relativistic. So maybe there's a different equation for photons, like the Klein-Gordon equation or the Dirac equation, but photons are handled by quantum electrodynamics. 

However, the key point here is that in quantum mechanics, the wavefunction of a particle has a frequency associated with it, and the Schrödinger equation connects the energy of the particle to that frequency. Therefore, even though the derivation here is for a massive particle, the same relation E = hν holds, showing the wave-particle duality: the particle has energy E, and the wave has frequency ν, connected by Planck's constant. 

So, putting it all together: starting from the wave-particle duality, we model particles with wavefunctions. These wavefunctions obey the Schrödinger equation. Plane wave solutions to the Schrödinger equation have a specific frequency ω. By applying the energy operator (Hamiltonian) to the wavefunction, we find that the energy E is equal to ħω, which translates to E = hν. Thus, quantum mechanics derives the E = hν relation from the wave nature of particles as described by the Schrödinger equation. 

Additionally, considering the photoelectric effect, Einstein proposed that light is quantized into photons with energy E = hν, which was confirmed by Millikan's experiments. But in quantum mechanics, this is extended to all particles, showing that the energy-frequency relation is a fundamental aspect of wave-particle duality, not just for photons. 

So, in summary, the derivation comes from applying the Schrödinger equation to a wave-like particle, finding that the energy eigenvalue is proportional to the angular frequency, which gives E = hν when converted to regular frequency. This bridges the particle property (energy) with the wave property (frequency), embodying wave-particle duality.

</details>

The derivation of the relation \( E = h\nu \) from wave-particle duality in quantum mechanics can be understood through the following key steps:

1. **Wave-Particle Duality and de Broglie Hypothesis**: 
   - Particles exhibit wave-like properties, with momentum \( p \) related to wavelength \( \lambda \) via \( p = \frac{h}{\lambda} \). For waves, the wave number \( k = \frac{2\pi}{\lambda} \), leading to \( p = \hbar k \), where \( \hbar = \frac{h}{2\pi} \).

2. **Wavefunction and Schrödinger Equation**:
   - A free particle is described by a wavefunction \( \Psi(x,t) = A e^{i(kx - \omega t)} \), a plane wave solution to the Schrödinger equation:
     \[
     -\frac{\hbar^2}{2m} \nabla^2 \Psi = i\hbar \frac{\partial \Psi}{\partial t}.
     \]
   - Substituting \( \Psi \) into the Schrödinger equation, the kinetic energy \( E = \frac{p^2}{2m} \) (particle property) is linked to the angular frequency \( \omega \) (wave property) through:
     \[
     E = \hbar \omega.
     \]

3. **Energy-Frequency Relation**:
   - Since \( \omega = 2\pi\nu \), substituting gives \( E = \hbar \cdot 2\pi\nu = h\nu \). This directly connects the particle's energy \( E \) to the wave's frequency \( \nu \).

4. **Operational Derivation**:
   - Applying the energy operator \( \hat{E} = i\hbar \frac{\partial}{\partial t} \) to the wavefunction yields:
     \[
     \hat{E}\Psi = i\hbar \frac{\partial}{\partial t} \Psi = \hbar \omega \Psi = E\Psi,
     \]
     confirming \( E = \hbar\omega = h\nu \).

**Conclusion**: Quantum mechanics derives \( E = h\nu \) by unifying particle-like energy and wave-like frequency through the Schrödinger equation. The wavefunction’s temporal oscillation encodes the energy via Planck’s constant, formalizing wave-particle duality. This relation, initially observed in photons (photoelectric effect), extends universally to all quantum entities, illustrating the intrinsic link between particle and wave properties.

