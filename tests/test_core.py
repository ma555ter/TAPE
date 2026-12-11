from src.core.tape import MobiusGlyphTape


def test_total_and_branch_volumes():
    tape = MobiusGlyphTape()
    assert len(tape.levels) == 21
    assert tape.total_active_nodes == 3972
    assert tape.upper_branch_nodes == 3894
    assert tape.pivot_nodes == 24
    assert tape.lower_fibonacci_nodes == 54
    assert tape.upper_branch_nodes + tape.pivot_nodes + tape.lower_fibonacci_nodes == 3972


def test_strict_monotonicity_and_ranges():
    tape = MobiusGlyphTape()
    counts = [lvl.nodes for lvl in tape.levels]
    # Monotonically non-increasing from 1257 down to 0
    assert counts == sorted(counts, reverse=True)
    assert tape.get_level(-10).node_range == (1, 1257)
    assert tape.get_level(0).node_range == (3895, 3918)
    assert tape.get_level(8).node_range == (3972, 3972)
    assert tape.get_level(9).node_range is None
    assert tape.get_level(10).node_range is None


def test_antipodal_sections():
    tape = MobiusGlyphTape()
    assert tape.antipodal_section(0)["density"] == 24
    assert tape.antipodal_section(1)["density"] == 66    # 45 + 21
    assert tape.antipodal_section(4)["density"] == 173   # 168 + 5
    assert tape.antipodal_section(8)["density"] == 505   # 504 + 1
    assert tape.antipodal_section(10)["density"] == 1257 # 1257 + 0


def test_mobius_double_period():
    tape = MobiusGlyphTape()
    traversal = tape.mobius_full_traversal()
    # 20 transitions per half-turn + 1 twist glue per half-turn = 42 records (40 level steps)
    level_steps = [t for t in traversal if "x180°" not in t[2]]
    assert len(level_steps) == 40
    assert traversal[-1][1] == "- -> +"
