# Two Detachments as a Punched Tape

Kharms's "Million" maps directly onto a **binary punched tape**:

### 1. Tape Structure: Two Data Tracks
* **Track 1 (Street):** 40 positions (boys).
* **Track 2 (Alley):** 40 positions (girls).
* **Sprocket Track:** The marching cadence (*"one, two, three, four"*) advancing the tape at a constant rate.

### 2. Quaternary & Binary Logic
Kharms uses base-4 grouping (a 4-bit nibble):
* **Detachment 1:** `4 + (4 × 4) + (4 × 4) + 4 = 40` bits (10 nibbles).
* **Detachment 2:** `40` bits.
* **Meeting (80):** Parallel readout merges both tracks into an 80-column record.
* **The Square ("Million"):** Register overflow (`801,040`), terminating abruptly at `"That is all."` (`EOF`).

```text
STREET (40):  ● ● ● ● | ●●●● ●●●● ●●●● ●●●● | ●●●● ●●●● ●●●● ●●●● | ● ● ● ●
SYNC (Step):  1 2 3 4 | 4×4 (16 steps)      | 4×4 (16 steps)      | +4 steps
ALLEY (40):   ● ● ● ● | ●●●● ●●●● ●●●● ●●●● | ●●●● ●●●● ●●●● ●●●● | ● ● ● ●
```
