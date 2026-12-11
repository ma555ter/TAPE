import sympy as sp
from src.core.tape import GlyphTape

def test_tape_invariant():
    x = sp.Symbol('x')
    tape = GlyphTape([x])
    assert tape.verify_invariant(x**2 - x*x)
