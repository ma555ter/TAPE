from src.core.tape import MobiusGlyphTape
from src.core.cycles import CycleSynchronizer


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

    # T = 0: Absolute zero (front side '+', node 1 at L_-10)
    s0 = sync.state_at_tick(0)
    assert s0.orientation == "+"
    assert s0.pyramid_node == 1
    assert s0.level_label == "L_-10"
    assert s0.is_full_resonance_1008

    # T = 166,824: Half-period resonance (21 full Mobius turns, 331 * 504 ticks)
    s_half = sync.state_at_tick(166824)
    assert s_half.orientation == "+"
    assert s_half.pyramid_node == 1
    assert s_half.is_half_resonance_504
    assert not s_half.is_full_resonance_1008

    # T = 333,648: Full absolute resonance
    s_full = sync.state_at_tick(333648)
    assert s_full.orientation == "+"
    assert s_full.pyramid_node == 1
    assert s_full.is_full_resonance_1008


def test_1008_boundaries_and_shift():
    sync = CycleSynchronizer()
    bounds = sync.cycle_1008_boundaries_in_pyramid()
    assert bounds[0]["level"] == "L_-10"  # Node 1008
    assert bounds[1]["level"] == "L_-9"   # Node 2016
    assert bounds[2]["level"] == "L_-7"   # Node 3024
    assert bounds[2]["remaining_nodes"] == 948  # 3972 - 3024 = 948 shift


def test_gardiner_tables_and_triads():
    from src.core.gardiner import (
        UNILATERAL_L0,
        BILATERAL_L1,
        MACRO_CLASSES_L_MINUS_4,
        get_gardiner_triad,
    )

    assert len(UNILATERAL_L0) == 24
    assert len(BILATERAL_L1) == 21
    assert len(MACRO_CLASSES_L_MINUS_4) == 7
    assert sum(c["capacity"] for c in MACRO_CLASSES_L_MINUS_4) == 168

    # Check triad decomposition (24 = 8 * 3, 21 = 7 * 3)
    t0_1 = get_gardiner_triad(0, 1)
    assert [s.gardiner_code for s in t0_1] == ["G1", "M17", "Z4"]

    t1_1 = get_gardiner_triad(1, 1)
    assert [s.gardiner_code for s in t1_1] == ["S34", "R11", "S40"]
