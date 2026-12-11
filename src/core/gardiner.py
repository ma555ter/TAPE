"""
Glyph Tape: Gardiner Hieroglyphic Tables
Concrete sign mappings for the Mobius Glyph Tape:
- L_0  (24 unilateral signs, 8 triads)
- L_1  (21 bilateral signs, 7 triads, F_8)
- L_-4 (7 semantic macro-classes x 24 signs = 168)
"""
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class HieroglyphSign:
    index: int              # 1-based position within level
    triad: int              # Triad index (1..8 for L_0, 1..7 for L_1)
    gardiner_code: str      # Standard Gardiner classification code
    glyph: str              # Unicode Egyptian Hieroglyph character
    transliteration: str    # Egyptological transliteration
    meaning_ru: str         # Depiction / semantic meaning


# L_0: 24 Unilateral Signs (Pivot Axis, 8 triads x 3 = 24)
UNILATERAL_L0: List[HieroglyphSign] = [
    # Triad 1: Glottal & Front Vocals
    HieroglyphSign(1,  1, "G1",  "\U0001313F", "ꜣ (ȝ)", "Египетский стервятник (гортанный взрыв)"),
    HieroglyphSign(2,  1, "M17", "\U000131CB", "j (i)", "Цветущий тростник"),
    HieroglyphSign(3,  1, "Z4",  "\U000133ED", "y",     "Две черты (двойной тростник)"),
    # Triad 2: Pharyngeals & Labial w
    HieroglyphSign(4,  2, "D36", "\U0001309D", "ꜥ (ˁ)", "Предплечье (айн)"),
    HieroglyphSign(5,  2, "G43", "\U00013171", "w",     "Птенец перепела"),
    HieroglyphSign(6,  2, "D58", "\U000130C0", "b",     "Голень со ступнёй"),
    # Triad 3: Labials & Horned Viper
    HieroglyphSign(7,  3, "Q3",  "\U000132AA", "p",     "Циновка / табурет"),
    HieroglyphSign(8,  3, "I9",  "\U00013191", "f",     "Рогатая гадюка"),
    HieroglyphSign(9,  3, "G17", "\U00013153", "m",     "Сова"),
    # Triad 4: Liquids & Glottal h
    HieroglyphSign(10, 4, "N35", "\U00013216", "n",     "Волнистая линия воды"),
    HieroglyphSign(11, 4, "D21", "\U0001308B", "r",     "Рот"),
    HieroglyphSign(12, 4, "O4",  "\U00013254", "h",     "Двор / укрытие из тростника"),
    # Triad 5: Emphatic & Velar Aspirates
    HieroglyphSign(13, 5, "V28", "\U0001339B", "ḥ",     "Скрученный фитиль"),
    HieroglyphSign(14, 5, "Aa1", "\U0001340D", "ḫ",     "Плацента / решето"),
    HieroglyphSign(15, 5, "F32", "\U00013121", "ẖ",     "Брюхо животного с хвостом"),
    # Triad 6: Sibilants & Pool
    HieroglyphSign(16, 6, "O34", "\U00013283", "z (s)", "Дверной засов"),
    HieroglyphSign(17, 6, "S29", "\U000132F4", "s",     "Сложенная ткань"),
    HieroglyphSign(18, 6, "N37", "\U00013219", "š",     "Прямоугольный пруд / бассейн"),
    # Triad 7: Velars
    HieroglyphSign(19, 7, "N29", "\U0001320E", "q (ḳ)", "Склон холма"),
    HieroglyphSign(20, 7, "V31", "\U000133A1", "k",     "Корзина с ручкой"),
    HieroglyphSign(21, 7, "W11", "\U000133BC", "g",     "Подставка для кувшина"),
    # Triad 8: Dentals & Palatals
    HieroglyphSign(22, 8, "X1",  "\U000133CF", "t",     "Хлебец"),
    HieroglyphSign(23, 8, "V13", "\U0001337F", "ṯ",     "Путы для скота"),
    HieroglyphSign(24, 8, "D46", "\U000130A7", "d / ḏ", "Кисть руки (в паре с коброй I10)"),
]


# L_1 (F_8 = 21): 21 Core Bilateral Phonograms (7 triads x 3 = 21)
BILATERAL_L1: List[HieroglyphSign] = [
    # Triad 1: Life, Stability, Dominion
    HieroglyphSign(1,  1, "S34", "\U000132F9", "ꜥnḫ", "Анкх (жизнь)"),
    HieroglyphSign(2,  1, "R11", "\U000132BD", "ḏd",  "Столб Джед (устойчивость)"),
    HieroglyphSign(3,  1, "S40", "\U000132FF", "wꜣs", "Скипетр Уас (власть)"),
    # Triad 2: Creation, Beauty, House
    HieroglyphSign(4,  2, "L1",  "\U000131A3", "ḫpr", "Скарабей (становление)"),
    HieroglyphSign(5,  2, "F35", "\U00013124", "nfr", "Сердце с трахеей (благо / красота)"),
    HieroglyphSign(6,  2, "O1",  "\U00013250", "pr",  "План дома"),
    # Triad 3: Word, Place, Sight
    HieroglyphSign(7,  3, "S43", "\U00013302", "mdw", "Посох (слово / речь)"),
    HieroglyphSign(8,  3, "Q1",  "\U000132A8", "st",  "Трон / место"),
    HieroglyphSign(9,  3, "D4",  "\U00013080", "jr",  "Глаз (делать / видеть)"),
    # Triad 4: Sky, Earth, Greatness
    HieroglyphSign(10, 4, "N1",  "\U000131EF", "pt",  "Небосвод"),
    HieroglyphSign(11, 4, "N16", "\U000131FF", "tꜣ",  "Полоса земли"),
    HieroglyphSign(12, 4, "G36", "\U0001316A", "wr",  "Ласточка (великий)"),
    # Triad 5: Son, Horus, God
    HieroglyphSign(13, 5, "G39", "\U0001316D", "zꜣ",  "Утка шилохвость (сын)"),
    HieroglyphSign(14, 5, "G5",  "\U00013143", "ḥr",  "Сокол (Хор / над)"),
    HieroglyphSign(15, 5, "R8",  "\U000132B9", "nṯr", "Храмовый штандарт (бог)"),
    # Triad 6: Soul, Spirit, Truth
    HieroglyphSign(16, 6, "G29", "\U00013161", "bꜣ",  "Птица Ба (душа)"),
    HieroglyphSign(17, 6, "D28", "\U00013093", "kꜣ",  "Поднятые руки Ка (жизненная сила)"),
    HieroglyphSign(18, 6, "C10", "\U0001305C", "mꜣꜥt","Богиня Маат (истина / порядок)"),
    # Triad 7: Lord, Ruler, Eternity
    HieroglyphSign(19, 7, "V30", "\U0001339F", "nb",  "Корзина (владыка / каждый)"),
    HieroglyphSign(20, 7, "S38", "\U000132FD", "ḥqꜣ", "Жезл правителя"),
    HieroglyphSign(21, 7, "N5",  "\U000131F3", "rꜥ",  "Солнечный диск (Ра / день)"),
]


# L_-4 (168 = 7 x 24): 7 Thematic Macro-Classes of Gardiner's Sign List
MACRO_CLASSES_L_MINUS_4 = [
    {"sector": 1, "sections": "A, B, C",    "capacity": 24, "theme": "Боги, люди и их занятия"},
    {"sector": 2, "sections": "D, E, F",    "capacity": 24, "theme": "Части тела человека и млекопитающие"},
    {"sector": 3, "sections": "G, H, I, K, L", "capacity": 24, "theme": "Птицы, амфибии, рыбы и беспозвоночные"},
    {"sector": 4, "sections": "M, N",       "capacity": 24, "theme": "Растения, небо, земля и вода"},
    {"sector": 5, "sections": "O, P, Q, R", "capacity": 24, "theme": "Архитектура, корабли, мебель и храмовая утварь"},
    {"sector": 6, "sections": "S, T, U, V", "capacity": 24, "theme": "Короны, регалии, оружие, ремёсла и верёвки"},
    {"sector": 7, "sections": "W, X, Y, Z, Aa", "capacity": 24, "theme": "Сосуды, хлеб, письмо и геометрические знаки"},
]


def get_gardiner_triad(level: int, triad_index: int) -> List[HieroglyphSign]:
    """Returns a 3-sign triad from L_0 (1..8) or L_1 (1..7)."""
    if level == 0:
        pool = UNILATERAL_L0
    elif level == 1:
        pool = BILATERAL_L1
    else:
        raise ValueError("Detailed sign triads are defined for level 0 (L_0) and level 1 (L_1).")
    result = [s for s in pool if s.triad == triad_index]
    if not result:
        raise ValueError(f"Invalid triad_index {triad_index} for level {level}.")
    return result
