from src.core.tape import MobiusGlyphTape
from src.core.cycles import CycleSynchronizer
from src.core.gardiner import (
LEVEL_SIGN_REGISTRY,
MACRO_CLASSES_L_MINUS_4,
get_level_signs,
get_gardiner_triad,
)
def test_total_and_branch_volumes():
tape = MobiusGlyphTape()
assert len(tape.levels) == 21
assert tape.total_active_nodes == 3972
assert tape.upper_branch_nodes == 3894
assert tape.pivot_nodes == 24
assert tape.lower_fibonacci_nodes == 54
def test_antipodal_sections():
tape = MobiusGlyphTape()
assert tape.antipodal_section(0)["density"] == 24
assert tape.antipodal_section(4)["density"] == 173   # 168 + 5
assert tape.antipodal_section(8)["density"] == 505   # 504 + 1
assert tape.antipodal_section(10)["density"] == 1257 # 1257 + 0
def test_cycle_synchronizer_invariants():
sync = CycleSynchronizer()
assert sync.verify_invariants()
s0 = sync.state_at_tick(0)
assert s0.orientation == "+"
assert s0.pyramid_node == 1
assert s0.level_label == "L_-10"
assert s0.is_full_resonance_1008
s_half = sync.state_at_tick(166824)
assert s_half.orientation == "+"
assert s_half.pyramid_node == 1
assert s_half.is_half_resonance_504
assert not s_half.is_full_resonance_1008
s_full = sync.state_at_tick(333648)
assert s_full.orientation == "+"
assert s_full.pyramid_node == 1
assert s_full.is_full_resonance_1008
def test_1008_boundaries_and_shift():
sync = CycleSynchronizer()
bounds = sync.cycle_1008_boundaries_in_pyramid()
assert bounds[0]["level"] == "L_-10"
assert bounds[1]["level"] == "L_-9"
assert bounds[2]["level"] == "L_-7"
assert bounds[2]["remaining_nodes"] == 948
def test_complete_gardiner_fibonacci_cascade():
tape = MobiusGlyphTape()
# Verify exact sign count matches tape level capacity for L_0 .. L_8
for lvl_idx in range(0, 9):
signs = get_level_signs(lvl_idx)
assert len(signs) == tape.get_level(lvl_idx).nodes
# L_0 (24) + L_1..L_8 (54) = 78 concrete signs
fib_sum = sum(len(LEVEL_SIGN_REGISTRY[k]) for k in range(1, 9))
assert fib_sum == 54
assert len(LEVEL_SIGN_REGISTRY[0]) + fib_sum == 78
assert len(MACRO_CLASSES_L_MINUS_4) == 7
assert sum(c["capacity"] for c in MACRO_CLASSES_L_MINUS_4) == 168
assert [s.gardiner_code for s in get_gardiner_triad(0, 1)] == ["G1", "M17", "Z4"]
assert [s.gardiner_code for s in get_gardiner_triad(1, 1)] == ["S34", "R11", "S40"]
