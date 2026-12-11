"""
Glyph Tape: Gardiner Hieroglyphic Tables
Complete sign mappings for the Mobius Glyph Tape:
    - L_0  (24 unilateral signs, 8 triads)
- L_1  (21 bilateral signs, 7 triads, F_8)
- L_2  (13 trilateral phonograms, F_7)
- L_3  (8 core logograms / ideograms, F_6)
- L_4  (5 primary semantic determinatives, F_5)
- L_5  (3 grammatical gender/number markers, F_4)
- L_6  (2 binary oppositions, F_3)
- L_7  (1 unity / cartouche sign, F_2)
- L_8  (1 prime origin sign, F_1)
- L_-4 (7 semantic macro-classes x 24 signs = 168)
"""
from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class HieroglyphSign:
    index: int              # 1-based position within level
    triad: int              # Triad/group index
    gardiner_code: str      # Standard Gardiner classification code
    glyph: str              # Unicode Egyptian Hieroglyph character
    transliteration: str    # Egyptological transliteration
    meaning_ru: str         # Depiction / semantic meaning


# L_0: 24 Unilateral Signs (Pivot Axis, 8 triads x 3 = 24)
UNILATERAL_L0: List[HieroglyphSign] = [
    HieroglyphSign(1,  1, "G1",  "\U0001313F", "ꜣ (ȝ)", "Египетский стервятник (гортанный взрыв)"),
    HieroglyphSign(2,  1, "M17", "\U000131CB", "j (i)", "Цветущий тростник"),
    HieroglyphSign(3,  1, "Z4",  "\U000133ED", "y",     "Две черты (двойной тростник)"),
    HieroglyphSign(4,  2, "D36", "\U0001309D", "ꜥ (ˁ)", "Предплечье (айн)"),
    HieroglyphSign(5,  2, "G43", "\U00013171", "w",     "Птенец перепела"),
    HieroglyphSign(6,  2, "D58", "\U000130C0", "b",     "Голень со ступнёй"),
    HieroglyphSign(7,  3, "Q3",  "\U000132AA", "p",     "Циновка / табурет"),
    HieroglyphSign(8,  3, "I9",  "\U00013191", "f",     "Рогатая гадюка"),
    HieroglyphSign(9,  3, "G17", "\U00013153", "m",     "Сова"),
    HieroglyphSign(10, 4, "N35", "\U00013216", "n",     "Волнистая линия воды"),
    HieroglyphSign(11, 4, "D21", "\U0001308B", "r",     "Рот"),
    HieroglyphSign(12, 4, "O4",  "\U00013254", "h",     "Двор / укрытие из тростника"),
    HieroglyphSign(13, 5, "V28", "\U0001339B", "ḥ",     "Скрученный фитиль"),
    HieroglyphSign(14, 5, "Aa1", "\U0001340D", "ḫ",     "Плацента / решето"),
    HieroglyphSign(15, 5, "F32", "\U00013121", "ẖ",     "Брюхо животного с хвостом"),
    HieroglyphSign(16, 6, "O34", "\U00013283", "z (s)", "Дверной засов"),
    HieroglyphSign(17, 6, "S29", "\U000132F4", "s",     "Сложенная ткань"),
    HieroglyphSign(18, 6, "N37", "\U00013219", "š",     "Прямоугольный пруд / бассейн"),
    HieroglyphSign(19, 7, "N29", "\U0001320E", "q (ḳ)", "Склон холма"),
    HieroglyphSign(20, 7, "V31", "\U000133A1", "k",     "Корзина с ручкой"),
    HieroglyphSign(21, 7, "W11", "\U000133BC", "g",     "Подставка для кувшина"),
    HieroglyphSign(22, 8, "X1",  "\U000133CF", "t",     "Хлебец"),
    HieroglyphSign(23, 8, "V13", "\U0001337F", "ṯ",     "Путы для скота"),
    HieroglyphSign(24, 8, "D46", "\U000130A7", "d / ḏ", "Кисть руки (в паре с коброй I10)"),
]

# L_1 (F_8 = 21): 21 Core Bilateral Phonograms (7 triads x 3 = 21)
BILATERAL_L1: List[HieroglyphSign] = [
    HieroglyphSign(1,  1, "S34", "\U000132F9", "ꜥnḫ", "Анкх (жизнь)"),
    HieroglyphSign(2,  1, "R11", "\U000132BD", "ḏd",  "Столб Джед (устойчивость)"),
    HieroglyphSign(3,  1, "S40", "\U000132FF", "wꜣs", "Скипетр Уас (власть)"),
    HieroglyphSign(4,  2, "L1",  "\U000131A3", "ḫpr", "Скарабей (становление)"),
    HieroglyphSign(5,  2, "F35", "\U00013124", "nfr", "Сердце с трахеей (благо / красота)"),
    HieroglyphSign(6,  2, "O1",  "\U00013250", "pr",  "План дома"),
    HieroglyphSign(7,  3, "S43", "\U00013302", "mdw", "Посох (слово / речь)"),
    HieroglyphSign(8,  3, "Q1",  "\U000132A8", "st",  "Трон / место"),
    HieroglyphSign(9,  3, "D4",  "\U00013080", "jr",  "Глаз (делать / видеть)"),
    HieroglyphSign(10, 4, "N1",  "\U000131EF", "pt",  "Небосвод"),
    HieroglyphSign(11, 4, "N16", "\U000131FF", "tꜣ",  "Полоса земли"),
    HieroglyphSign(12, 4, "G36", "\U0001316A", "wr",  "Ласточка (великий)"),
    HieroglyphSign(13, 5, "G39", "\U0001316D", "zꜣ",  "Утка шилохвость (сын)"),
    HieroglyphSign(14, 5, "G5",  "\U00013143", "ḥr",  "Сокол (Хор / над)"),
    HieroglyphSign(15, 5, "R8",  "\U000132B9", "nṯr", "Храмовый штандарт (бог)"),
    HieroglyphSign(16, 6, "G29", "\U00013161", "bꜣ",  "Птица Ба (душа)"),
    HieroglyphSign(17, 6, "D28", "\U00013093", "kꜣ",  "Поднятые руки Ка (жизненная сила)"),
    HieroglyphSign(18, 6, "C10", "\U0001305C", "mꜣꜥt","Богиня Маат (истина / порядок)"),
    HieroglyphSign(19, 7, "V30", "\U0001339F", "nb",  "Корзина (владыка / каждый)"),
    HieroglyphSign(20, 7, "S38", "\U000132FD", "ḥqꜣ", "Жезл правителя"),
    HieroglyphSign(21, 7, "N5",  "\U000131F3", "rꜥ",  "Солнечный диск (Ра / день)"),
]

# L_2 (F_7 = 13): Key Trilateral Phonograms
TRILATERAL_L2: List[HieroglyphSign] = [
    HieroglyphSign(1,  1, "R4",  "\U000132B5", "ḥtp",  "Жертвенник (мир / покой)"),
    HieroglyphSign(2,  1, "F12", "\U0001310B", "wsr",  "Голова шакала на шесте (могущество)"),
    HieroglyphSign(3,  1, "S42", "\U00013301", "sḫm",  "Скипетр Сехем (сила / облик)"),
    HieroglyphSign(4,  2, "D10", "\U00013086", "wḏꜣ",  "Око Уджат (целостность / исцеление)"),
    HieroglyphSign(5,  2, "N14", "\U000131FC", "sbꜣ",  "Звезда (учение / врата)"),
    HieroglyphSign(6,  2, "D45", "\U000130A6", "ḏsr",  "Рука со скипетром (священный)"),
    HieroglyphSign(7,  3, "O29", "\U0001327E", "ꜥꜣ",   "Деревянная колонна (великий)"),
    HieroglyphSign(8,  3, "U1",  "\U00013333", "mꜣꜣ",  "Серп (видеть / истинный)"),
    HieroglyphSign(9,  3, "F31", "\U00013120", "ms",   "Три шкуры лисицы (рождать)"),
    HieroglyphSign(10, 4, "V29", "\U0001339D", "sk / wꜣḥ", "Метёлка (длиться / возлагать)"),
    HieroglyphSign(11, 4, "P8",  "\U000132A3", "ḫrw",  "Весло (голос)"),
    HieroglyphSign(12, 4, "T12", "\U00013318", "rwḏ",  "Тетива лука (крепкий / прочный)"),
    HieroglyphSign(13, 5, "O35", "\U00013284", "snb",  "Засов с ногами (здравие / целостность)"),
]

# L_3 (F_6 = 8): Core Logograms / Ideograms
LOGOGRAMS_L3: List[HieroglyphSign] = [
    HieroglyphSign(1, 1, "M23", "\U000131D3", "nsw",  "Осока (царь Верхнего Египта)"),
    HieroglyphSign(2, 1, "L2",  "\U000131A4", "bjt",  "Пчела (царь Нижнего Египта)"),
    HieroglyphSign(3, 1, "F34", "\U00013123", "jb",   "Сердце (сознание / воля)"),
    HieroglyphSign(4, 2, "V10", "\U0001338B", "rn",   "Овальный картуш (имя)"),
    HieroglyphSign(5, 2, "G25", "\U0001315D", "ꜣḫ",   "Хохлатый ибис (просветлённый дух Ах)"),
    HieroglyphSign(6, 2, "N17", "\U00013200", "ḏt",   "Земля с песчинками (вечность Джет)"),
    HieroglyphSign(7, 3, "N36", "\U00013218", "mr",   "Канал с водой (любить / канал)"),
    HieroglyphSign(8, 3, "O6",  "\U00013256", "ḥwt",  "План ограды / храма (обитель)"),
]

# L_4 (F_5 = 5): Five Primary Semantic Determinatives
DETERMINATIVES_L4: List[HieroglyphSign] = [
    HieroglyphSign(1, 1, "A1",  "\U00013000", "[det:man]",   "Сидящий мужчина (человек / личность)"),
    HieroglyphSign(2, 1, "B1",  "\U00013050", "[det:woman]", "Сидящая женщина (женский род / богиня)"),
    HieroglyphSign(3, 1, "G7",  "\U00013146", "[det:god]",   "Сокол на штандарте (божественное)"),
    HieroglyphSign(4, 2, "N25", "\U00013209", "[det:land]",  "Три холма (чужеземная страна / пустыня)"),
    HieroglyphSign(5, 2, "Y1",  "\U000133DB", "[det:abstr]", "Свиток папируса (письмо / абстрактное понятие)"),
]

# L_5 (F_4 = 3): Three Grammatical Gender / Number Markers
GRAMMATICAL_L5: List[HieroglyphSign] = [
    HieroglyphSign(1, 1, "X1",  "\U000133CF", ".t", "[gram:fem] Окончание женского рода"),
    HieroglyphSign(2, 1, "Z2",  "\U000133EB", ".w", "[gram:pl] Три вертикальные черты (множественное число)"),
    HieroglyphSign(3, 1, "Z1",  "\U000133E4", ".1", "[gram:sg] Вертикальная черта (единственное число / идеограмма)"),
]

# L_6 (F_3 = 2): Binary Oppositions (Upper / Lower, Dual Symmetry)
OPPOSITIONS_L6: List[HieroglyphSign] = [
    HieroglyphSign(1, 1, "M26", "\U000131D6", "šmꜥw", "Цветущая лилия (Юг / Верхний Египет)"),
    HieroglyphSign(2, 1, "M15", "\U000131C9", "mḥw",  "Куст папируса (Север / Нижний Египет)"),
]

# L_7 (F_2 = 1): Single Sign of Unity / Eternal Enclosure
UNITY_L7: List[HieroglyphSign] = [
    HieroglyphSign(1, 1, "V9",  "\U0001338A", "šn",   "Кольцо Шен (замкнутый круг единства и бесконечности)"),
]

# L_8 (F_1 = 1): Prime Origin Sign / Reading Start
PRIME_L8: List[HieroglyphSign] = [
    HieroglyphSign(1, 1, "N5",  "\U000131F3", "zp-tpy", "Первознак (точка начала чтения и творения)"),
]

# Combined registry for active levels L_0 .. L_8 (24 + 54 = 78 signs)
LEVEL_SIGN_REGISTRY: Dict[int, List[HieroglyphSign]] = {
    0: UNILATERAL_L0,
    1: BILATERAL_L1,
    2: TRILATERAL_L2,
    3: LOGOGRAMS_L3,
    4: DETERMINATIVES_L4,
    5: GRAMMATICAL_L5,
    6: OPPOSITIONS_L6,
    7: UNITY_L7,
    8: PRIME_L8,
}

# L_-4 (168 = 7 x 24): 7 Thematic Macro-Classes of Gardiner's Sign List
MACRO_CLASSES_L_MINUS_4 = [
    {"sector": 1, "sections": "A, B, C",       "capacity": 24, "theme": "Боги, люди и их занятия"},
    {"sector": 2, "sections": "D, E, F",       "capacity": 24, "theme": "Части тела человека и млекопитающие"},
    {"sector": 3, "sections": "G, H, I, K, L", "capacity": 24, "theme": "Птицы, амфибии, рыбы и беспозвоночные"},
    {"sector": 4, "sections": "M, N",          "capacity": 24, "theme": "Растения, небо, земля и вода"},
    {"sector": 5, "sections": "O, P, Q, R",    "capacity": 24, "theme": "Архитектура, корабли, мебель и храмовая утварь"},
    {"sector": 6, "sections": "S, T, U, V",    "capacity": 24, "theme": "Короны, регалии, оружие, ремёсла и верёвки"},
    {"sector": 7, "sections": "W, X, Y, Z, Aa","capacity": 24, "theme": "Сосуды, хлеб, письмо и геометрические знаки"},
]


def get_level_signs(level: int) -> List[HieroglyphSign]:
    """Returns all concrete Gardiner signs mapped to level L_0 .. L_8."""
    if level not in LEVEL_SIGN_REGISTRY:
        raise ValueError("Concrete sign tables are defined for levels 0..8 (L_0 .. L_8).")
    return LEVEL_SIGN_REGISTRY[level]

def get_gardiner_triad(level: int, triad_index: int) -> List[HieroglyphSign]:
    """Returns a 3-sign triad from L_0 (1..8) or L_1 (1..7)."""
    if level not in (0, 1):
        raise ValueError("Detailed 3-sign triads are defined for level 0 (L_0) and level 1 (L_1).")
    result = [s for s in LEVEL_SIGN_REGISTRY[level] if s.triad == triad_index]
    if not result:
        raise ValueError(f"Invalid triad_index {triad_index} for level {level}.")
    return result
