# Ultimate Reduction: One Byte, One Bit, One Quantum

### 1. One Byte, One Law
Compressing the system into an 8-bit state (`b7..b0`):
* **High Nibble (`b7..b4`):** Mobius phase (`0`/`1`), Turning Point flag, and the 2-bit Kharms cadence (`00..11`).
* **Low Nibble (`b3..b0`):** Instantaneous phases of the four data strips (`40, 17, 19, 31`).
* **Single Transition Law:** `Byte_{t+1} = F(Byte_t)` — shift bits along the ring, test key parity (`XOR`), and invert on twist.

### 2. One Bit, One Law
At the atomic limit (`b ∈ {0, 1}`), only one active rule exists—**negation (`NOT`)**:
`b_{t+1} = ¬b_t = 1 - b_t` (`0 -> 1 -> 0` across two ticks).

### 3. Physics: One Quantum, One Law
* **One Quantum (`ħ` / Spin-1/2 Qubit):** Action is quantized in units of `ħ ≈ 1.054 × 10⁻³⁴ J·s`. Like a Mobius strip, a spin-1/2 particle inverts its wavefunction sign after a `360°` rotation (`|ψ⟩ → -|ψ⟩`) and requires a full `720°` double-pass to return to `|ψ⟩`.
* **One Law (Principle of Least Action, `δS = 0`):** Every trajectory explores all phase paths (`e^{iS/ħ}`); out-of-phase paths cancel out, leaving only the resonant path of stationary action.
