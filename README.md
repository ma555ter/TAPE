[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25083256.svg)](https://doi.org/10.5281/zenodo.25083256) [![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25083134.svg)](https://doi.org/10.5281/zenodo.25083134)

# TAPE (Glyph Tape)

A foundational mathematical core and template repository implementing the **21-level Mobius Glyph Tape** (\(L_{-10} \dots L_{10}\), 3972 active nodes), **multi-cycle phase synchronization** (LCM = 333,648 ticks), and **Gardiner Egyptian Hieroglyphic mappings**.

## Architecture & Modules

* `src/core/tape.py` — **MobiusGlyphTape**: 21-level pyramid structure (\(L_{-10} \dots L_{10}\)) folded around the central pivot L₀ = 24, antipodal section mapping (\(L_{-k} \leftrightarrow L_k\)), and 40-step double-period Mobius traversal (7944 node states).
* `src/core/cycles.py` — **CycleSynchronizer**: phase coupling of the 6 internal cycles (3, 7, 21, 24, 168, 504 → 1008) with the 3972-node pyramid over the 333,648-tick absolute resonance period.
* `src/core/gardiner.py` — **Gardiner Hieroglyphic Tables**: complete Unicode mappings, transliterations, and triad decompositions for L₀ (24 unilateral signs), \(L_1 \dots L_8\) (54 signs of the core Fibonacci cascade), and L₋₄ (7 × 24 = 168 thematic macro-classes).
* `docs/SPECIFICATION.md` — Complete mathematical and hieroglyphic specification tables.
* `tests/test_core.py` — Automated `pytest` suite verifying all structural invariants, node ranges, resonance ticks, and sign counts.

## Quick Start

```bash
pip install -r requirements.txt
PYTHONPATH=. pytest
```

### Example Usage

```python
from src.core.tape import MobiusGlyphTape
from src.core.cycles import CycleSynchronizer
from src.core.gardiner import get_gardiner_triad

tape = MobiusGlyphTape()
print(tape.total_active_nodes)        # 3972
print(tape.antipodal_section(8))      # L_-8 (504) <-> L_8 (1), density = 505

sync = CycleSynchronizer(tape)
print(sync.state_at_tick(333648))     # Full absolute resonance at node 1 (L_-10, '+')
print(get_gardiner_triad(1, 1))       # [S34 (ꜥnḫ), R11 (ḏd), S40 (wꜣs)]
```

## CLI Export & Inspection

Export tables to CSV or JSON, or inspect any tick directly from the command line:

```bash
# Export 21-level Mobius pyramid
python -m src.cli export-levels --format csv -o exports/levels.csv

# Export all 78 Gardiner signs (L_0 .. L_8)
python -m src.cli export-gardiner --format json -o exports/gardiner_78.json

# Export all 332 resonance checkpoints across the 333,648-tick period
python -m src.cli export-resonances --step 1008 --format csv -o exports/resonances.csv

# Inspect exact state and Gardiner glyph at tick 3894 (L_0 start)
python -m src.cli tick 3894
```