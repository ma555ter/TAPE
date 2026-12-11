"""
Glyph Tape: Foundational Mathematical Core
"""
import sympy as sp

class GlyphTape:
    def __init__(self, symbols=None):
        self.symbols = symbols or []

    def verify_invariant(self, expr):
        return sp.simplify(expr) == 0
