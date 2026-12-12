# Counter-Moving Detachments

When **two detachments march toward each other**, the system becomes a **bidirectional reader**:

```text
Tape A (40) ---> [ ● ● ● ● | 4×4 | 4×4 | ● ● ● ● ] --->
                                                    [ MEETING NODE (80) ]
                <--- [ ● ● ● ● | 4×4 | 4×4 | ● ● ● ● ] <--- Tape B (40)
```

### Readout Logic at the Intersection
* **Interleaving:** Two 40-bit streams weave together at half-step intervals into a single 80-position strip.
* **Logical AND / Coincidence:** Aligned perforations create simultaneous optical/pin pass-through.
* **Phase Shift in Kharms's Text:** Before meeting, each detachment counts `4 + 16 + 16 + 4 = 40`. At collision (`80`), the internal grouping compresses into an asymmetric pulse: `4 + 16 + 56 + 4 = 80`.
