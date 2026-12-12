# Mobius Strip Topology

Closing the 40-step strip with a **180° half-twist** turns the punched tape into a **single-sided Mobius loop**:

* **First Pass (Street, 40 steps):** Reads the front side (boys).
* **Twist Point (Turning on the Square):** The 180° twist flips the strip seamlessly into the reverse pass without breaking continuity.
* **Second Pass (Alley, 40 steps):** Reads the remaining 40 positions in mirror inversion.
* **Full Cycle:** `40 + 40 = 80` logical ticks per closed loop, with no `EOF` marker—halted only by breaking the strip (`"That is all."`).

```text
[ Start: 40 (Street) ] ---> ( 180° Twist / Square ) ---> [ Reverse Side: 40 (Alley) ]
         ^                                                              |
         +------------------- [ Loop Closure = 80 bits ] ---------------+
```
