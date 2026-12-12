# Parity Symmetry & Self-Clocking

### 1. Parity Symmetry (Boys = Girls = 40)
With both halves equal (`40` and `40`), `40 mod 4 = 0` and `80 mod 4 = 0`. On a two-track Mobius strip, the 180° twist swaps Track A and Track B at step 40, balancing wear and phase evenly across the 80-tick cycle.

### 2. Self-Clocking (No Sync Pulse Needed)
Because the marching steps themselves carry the cadence, the dedicated sprocket track is removed. Alternating or quadrature steps (`1-2-3-4`) act as a self-clocking edge trigger, and the track-swap at step 40 automatically marks the turnaround without control bits.

### 3. Single-Bit Reduction (Sending the Girls Home)
If `boys == girls`, the second track is redundant duplication. Removing it leaves a **single-track 40-step Mobius strip** that still produces **80 logical ticks** (`40` front + `40` inverted back) via topology alone.
