# Turning on the Square

When two counter-moving streams **turn onto the square**, a 1D punched tape transforms into a **2D matrix** operating in **boustrophedon** ("as the ox plows"):

```text
  Street (40) --->   [ TURNING POINT ]   <--- Alley (40)
                          ||  ||
                          \/  \/  (onto the square, 80 wide)
                  +--------------------+

                  | ● ● ● ● ... (80)   |  <-- Row 1
                  | ● ● ● ● ... (80)   |  <-- Row 2 (reverse)
                  | ...                |
                  |   MILLION (X × Y)  |
                  +--------------------+
```

### Register Explosion ("Almost a Million")
On the square, linear addition (`40 + 40 = 80`) switches to multiplicative scaling:
`4 + (4 × 4) + (104 × 4) + (150 × 4) + (200,000 × 4) + 4 = 801,040`.
