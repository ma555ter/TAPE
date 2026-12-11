"""
Glyph Tape: Phase Synchronization & Cycle Coupling Engine
Couples the 6 internal cycles (3, 7, 21, 24, 168, 504 -> 1008 Mobius period)
with the 3972-node pyramid (7944 double-pass Mobius states) over LCM = 333,648 ticks,
resolving concrete Gardiner hieroglyphs for active nodes on L_0 .. L_8 and L_-4.
"""
import math
from dataclasses import dataclass
from typing import Dict, List, Optional
from src.core.tape import MobiusGlyphTape
from src.core.gardiner import (
    HieroglyphSign,
    LEVEL_SIGN_REGISTRY,
    MACRO_CLASSES_L_MINUS_4,
)

@dataclass(frozen=True)
class TickState:
    tick: int
    orientation: str                      # '+' (front) or '-' (back after 180° twist)
    reading_polarity: str                 # 'direct' on '+' or 'mirrored' on '-'
    pyramid_node: int                     # 1..3972
    level_label: str                      # L_-10 .. L_8
    local_offset: int                     # 1-based position within the level
    gardiner_domain: str                  # Semantic / functional mapping
    hieroglyph: Optional[HieroglyphSign]  # Concrete Gardiner sign for L_0 .. L_8
    macro_class: Optional[dict]           # Thematic sector (1..7) for L_-4
    cycle_phases: Dict[int, int]
    is_half_resonance_504: bool
    is_full_resonance_1008: bool

class CycleSynchronizer:
    BASE_CYCLES = (3, 7, 21, 24, 168, 504)
    HALF_TICK_CYCLE = 504
    FULL_TICK_CYCLE = 1008
    PYRAMID_VOLUME = 3972
    MOBIUS_STATES = 7944
    ABSOLUTE_PERIOD = 333648  # lcm(1008, 3972) == lcm(1008, 7944)

    GARDINER_MAP = {
        -10: "Полный комбинаторный словарь графем (1257)",
        -9:  "Позднепериодные и птолемеевские графемы (777)",
        -8:  "Полное ядро классического списка Гардинера (21x24 = 504)",
        -7:  "Редкие и локальные храмовые графемы (480)",
        -6:  "Составные лигатуры и картушные комбинации (297)",
        -5:  "Расширенные тематические подкатегории Гардинера (183)",
        -4:  "7 тематических макроклассов по 24 знака (7x24 = 168)",
        -3:  "Смешанные фонетико-идеографические группы (114)",
        -2:  "Трёхсогласные слоговые блоки (69)",
        -1:  "Базовые двухсогласные корни (45)",
        0:   "Ось кручения: 24 односогласных знака (базовый алфавит)",
        1:   "Устойчивые двухсогласные фонограммы (F_8 = 21)",
        2:   "Ключевые трёхсогласные фонограммы (F_7 = 13)",
        3:   "Базовые логограммы / идеограммы (F_6 = 8)",
        4:   "Пять главных смысловых детерминативов (F_5 = 5)",
        5:   "Три грамматических маркёра рода/числа (F_4 = 3)",
        6:   "Бинарные оппозиции (F_3 = 2)",
        7:   "Единичный знак единства / божественного имени (F_2 = 1)",
        8:   "Первознак / точка начала чтения (F_1 = 1)",
    }

    def __init__(self, tape: MobiusGlyphTape = None):
        self.tape = tape or MobiusGlyphTape()

    def verify_invariants(self) -> bool:
        assert math.lcm(*self.BASE_CYCLES) == self.HALF_TICK_CYCLE
        assert math.gcd(self.MOBIUS_STATES, self.FULL_TICK_CYCLE) == 24
        assert math.lcm(self.FULL_TICK_CYCLE, self.PYRAMID_VOLUME) == self.ABSOLUTE_PERIOD
        assert math.lcm(self.FULL_TICK_CYCLE, self.MOBIUS_STATES) == self.ABSOLUTE_PERIOD
        return True

    def locate_node(self, node_id: int):
        """Finds level and local 1-based offset for a pyramid node in 1..3972."""
        if not 1 <= node_id <= self.PYRAMID_VOLUME:
            raise ValueError(f"Node ID must be in 1..{self.PYRAMID_VOLUME}")
        for lvl in self.tape.levels:
            if lvl.node_range and lvl.node_range[0] <= node_id <= lvl.node_range[1]:
                local_offset = node_id - lvl.node_range[0] + 1
                return lvl, local_offset
        raise RuntimeError("Node outside active levels")

    def resolve_gardiner_sign(self, level_index: int, local_offset: int) -> Optional[HieroglyphSign]:
        """Returns the concrete HieroglyphSign for levels 0..8 based on 1-based local_offset."""
        signs = LEVEL_SIGN_REGISTRY.get(level_index)
        if signs and 1 <= local_offset <= len(signs):
            return signs[local_offset - 1]
        return None

    def resolve_macro_class(self, level_index: int, local_offset: int) -> Optional[dict]:
        """Returns the thematic macro-class (1..7) for level L_-4 (168 = 7 x 24)."""
        if level_index == -4 and 1 <= local_offset <= 168:
            sector_idx = (local_offset - 1) // 24
            return MACRO_CLASSES_L_MINUS_4[sector_idx]
        return None

    def state_at_tick(self, tick: int) -> TickState:
        """Computes exact system phase, Mobius side, active node, and Gardiner sign at a given 0-based tick."""
        t = tick % self.ABSOLUTE_PERIOD
        mobius_pos = t % self.MOBIUS_STATES
        orientation = "+" if mobius_pos < self.PYRAMID_VOLUME else "-"
        reading_polarity = "direct" if orientation == "+" else "mirrored"
        node_id = (mobius_pos % self.PYRAMID_VOLUME) + 1
        lvl, local_offset = self.locate_node(node_id)

        phases = {c: t % c for c in self.BASE_CYCLES}
        return TickState(
            tick=tick,
            orientation=orientation,
            reading_polarity=reading_polarity,
            pyramid_node=node_id,
            level_label=lvl.label,
            local_offset=local_offset,
            gardiner_domain=self.GARDINER_MAP.get(lvl.index, ""),
            hieroglyph=self.resolve_gardiner_sign(lvl.index, local_offset),
            macro_class=self.resolve_macro_class(lvl.index, local_offset),
            cycle_phases=phases,
            is_half_resonance_504=(t % self.HALF_TICK_CYCLE == 0),
            is_full_resonance_1008=(t % self.FULL_TICK_CYCLE == 0),
        )

    def cycle_1008_boundaries_in_pyramid(self) -> List[dict]:
        """Maps 1008-tick cycle completions (1008, 2016, 3024) onto pyramid levels."""
        boundaries = []
        for k in (1, 2, 3):
            node_id = k * self.FULL_TICK_CYCLE
            lvl, offset = self.locate_node(node_id)
            boundaries.append({
                "cycle_number": k,
                "tick_node": node_id,
                "level": lvl.label,
                "local_offset": offset,
                "remaining_nodes": self.PYRAMID_VOLUME - node_id,
            })
        return boundaries
