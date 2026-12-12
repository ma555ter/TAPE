# Command Tape Principle & Conditional Branching

### 1. Recursive Command Strip (Von Neumann Mobius Architecture)
When an instruction is encoded on its own Mobius loop (`L_cmd`) mounted on the same key:
* **Self-Inversion:** During the forward pass (`0 -> L_cmd`), the key reads direct opcodes (`ADD`, `SHIFT_R`, `WRITE`). After the 180° twist at `L_cmd`, the same physical perforations are read inverted (`SUB`, `SHIFT_L`, `READ`)—turning every program into its own anti-program automatically.
* **Minimal 4-Tick Microcode (`L_cmd = 2`, `2L_cmd = 4`):** Two physical cells (`A, B`) unfold into four operations (`+A, +B, -A, -B`), matching Kharms's `"one, two, three, four"` cadence and dividing `801,040` cleanly `200,260` times.

### 2. Conditional Branching Without Breaking the Loop
Because a continuous Mobius strip cannot jump across empty space (`JMP`), branching is achieved via:
1. **Predicated Masking (`EXEC` vs `NOP`):** Each command cell carries a data-phase mask. If the data strips match the mask, the instruction fires; otherwise it executes a cold `NOP`. The front pass evaluates `IF`, and the inverted back pass evaluates `ELSE`.
2. **Multi-Track Switching:** A designated data strip acts as a branch flag, shifting the read head between Track A (`+` phase) and Track B (`-` phase).
3. **Slip-Step Skipping:** On a match condition, the key clutch advances the command strip by multiple steps without engaging the read pins.
