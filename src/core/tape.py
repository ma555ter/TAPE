"""
Glyph Tape: Foundational Mathematical Core
Implements the 21-level (L_-10 ... L_10) Mobius Glyph Tape architecture (3972 active nodes).
"""
from dataclasses import dataclass
from typing import List, Tuple, Optional


@dataclass(frozen=True)
class TapeLevel:
    index: int                  # Level index from -10 to 10
    label: str                  # L_-10 .. L_10
    formula: str                # Structural formula / origin
    nodes: int                  # Active nodes on this level
    node_range: Optional[Tuple[int, int]]  # 1-based inclusive range (start, end)
    cumulative: int             # Cumulative active nodes from L_-10


class MobiusGlyphTape:
    """
    Represents the 2x10 Mobius cycle folded around the central pivot L_0 = 24.
    Total active nodes: 3972. Full Mobius period: 40 steps (7944 node states).
    """

    RAW_SPEC = [
        (-10, "L_-10", "Новая вершина (777 + 480)", 1257),
        (-9,  "L_-9",  "Уровень (480 + 297)", 777),
        (-8,  "L_-8",  "Надстройка (504 = 21 * 24)", 504),
        (-7,  "L_-7",  "Уровень (297 + 183)", 480),
        (-6,  "L_-6",  "Уровень (183 + 114)", 297),
        (-5,  "L_-5",  "Уровень (114 + 69)", 183),
        (-4,  "L_-4",  "Надстройка (168 = 7 * 24)", 168),
        (-3,  "L_-3",  "Уровень (69 + 45)", 114),
        (-2,  "L_-2",  "Уровень (45 + 24)", 69),
        (-1,  "L_-1",  "Уровень (24 + 21)", 45),
        (0,   "L_0",   "Опорная надстройка (21 + 3)", 24),
        (1,   "L_1",   "F_8 (13 + 8)", 21),
        (2,   "L_2",   "F_7 (8 + 5)", 13),
        (3,   "L_3",   "F_6 (5 + 3)", 8),
        (4,   "L_4",   "F_5 (3 + 2)", 5),
        (5,   "L_5",   "F_4 (2 + 1)", 3),
        (6,   "L_6",   "F_3 (1 + 1)", 2),
        (7,   "L_7",   "F_2 (1 + 0)", 1),
        (8,   "L_8",   "F_1 (единичный узел)", 1),
        (9,   "L_9",   "F_0 (нулевой уровень)", 0),
        (10,  "L_10",  "Терминальный сток (∅)", 0),
    ]

    def __init__(self):
        self.levels: List[TapeLevel] = []
        self._by_index = {}
        cumulative = 0

        for idx, label, formula, nodes in self.RAW_SPEC:
            if nodes > 0:
                start = cumulative + 1
                end = cumulative + nodes
                node_range = (start, end)
                cumulative = end
            else:
                node_range = None

            lvl = TapeLevel(idx, label, formula, nodes, node_range, cumulative)
            self.levels.append(lvl)
            self._by_index[idx] = lvl

    @property
    def total_active_nodes(self) -> int:
        return self.levels[-1].cumulative

    @property
    def upper_branch_nodes(self) -> int:
        return sum(self._by_index[k].nodes for k in range(-10, 0))

    @property
    def lower_fibonacci_nodes(self) -> int:
        return sum(self._by_index[k].nodes for k in range(1, 9))

    @property
    def pivot_nodes(self) -> int:
        return self._by_index[0].nodes

    def get_level(self, index: int) -> TapeLevel:
        return self._by_index[index]

    def antipodal_section(self, k: int) -> dict:
        """Returns paired layers (L_-k on + side, L_k on - side) for section k in 0..10."""
        if not 0 <= k <= 10:
            raise ValueError("Section k must be between 0 and 10.")
        front = self._by_index[-k]
        back = self._by_index[k]
        density = front.nodes if k == 0 else front.nodes + back.nodes
        return {
            "section": k,
            "front_plus": front,
            "back_minus": back,
            "density": density,
        }

    def mobius_full_traversal(self) -> List[Tuple[int, str, str]]:
        """
        Generates the 40-step double traversal (2 full passes of 20 transitions)
        required to return to the starting phase (+).
        """
        trajectory = []
        step = 0
        for phase in ("+", "-"):
            for idx in range(-10, 10):
                step += 1
                curr_lvl = self._by_index[idx]
                next_lvl = self._by_index[idx + 1]
                trajectory.append((step, phase, f"{curr_lvl.label} -> {next_lvl.label}"))
            # Twist glue at L_10 -> L_-10
            next_phase = "-" if phase == "+" else "+"
            trajectory.append((step, f"{phase} -> {next_phase}", "L_10 (∅) x180°-> L_-10"))
        return trajectory
