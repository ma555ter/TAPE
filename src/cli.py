"""
Glyph Tape: Command-Line Interface for Exporting Tables & Querying Tick States
"""
import argparse
import csv
import json
import os
from dataclasses import asdict
from typing import List, Dict, Any

from src.core.tape import MobiusGlyphTape
from src.core.cycles import CycleSynchronizer
from src.core.gardiner import LEVEL_SIGN_REGISTRY


def _ensure_parent_dir(filepath: str) -> None:
    parent = os.path.dirname(filepath)
    if parent:
        os.makedirs(parent, exist_ok=True)


def _write_output(rows: List[Dict[str, Any]], fmt: str, output_path: str) -> None:
    _ensure_parent_dir(output_path)
    if fmt == "json":
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False, indent=2)
    elif fmt == "csv":
        if not rows:
            return
        with open(output_path, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
    else:
        raise ValueError(f"Unsupported format: {fmt}")


def build_levels_rows(tape: MobiusGlyphTape) -> List[Dict[str, Any]]:
    rows = []
    for lvl in tape.levels:
        start, end = lvl.node_range if lvl.node_range else (None, None)
        rows.append({
            "index": lvl.index,
            "label": lvl.label,
            "formula": lvl.formula,
            "nodes": lvl.nodes,
            "range_start": start,
            "range_end": end,
            "cumulative": lvl.cumulative,
        })
    return rows


def build_gardiner_rows() -> List[Dict[str, Any]]:
    rows = []
    for lvl_idx, signs in LEVEL_SIGN_REGISTRY.items():
        for sign in signs:
            rows.append({
                "level": f"L_{lvl_idx}",
                "level_index": lvl_idx,
                "index_in_level": sign.index,
                "triad": sign.triad,
                "gardiner_code": sign.gardiner_code,
                "glyph": sign.glyph,
                "transliteration": sign.transliteration,
                "meaning_ru": sign.meaning_ru,
            })
    return rows


def build_resonance_rows(sync: CycleSynchronizer, step: int = 1008) -> List[Dict[str, Any]]:
    rows = []
    for tick in range(0, sync.ABSOLUTE_PERIOD + 1, step):
        st = sync.state_at_tick(tick)
        rows.append({
            "tick": st.tick,
            "orientation": st.orientation,
            "reading_polarity": st.reading_polarity,
            "pyramid_node": st.pyramid_node,
            "level": st.level_label,
            "local_offset": st.local_offset,
            "gardiner_code": st.hieroglyph.gardiner_code if st.hieroglyph else "",
            "glyph": st.hieroglyph.glyph if st.hieroglyph else "",
            "is_half_resonance_504": st.is_half_resonance_504,
            "is_full_resonance_1008": st.is_full_resonance_1008,
        })
    return rows


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(
        prog="tape-cli",
        description="CLI tool for Mobius Glyph Tape & Gardiner Hieroglyphic Core",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # 1. export-levels
    p_lvl = sub.add_parser("export-levels", help="Export 21-level Mobius pyramid table")
    p_lvl.add_argument("--format", choices=["csv", "json"], default="csv")
    p_lvl.add_argument("-o", "--output", default="exports/levels.csv")

    # 2. export-gardiner
    p_grd = sub.add_parser("export-gardiner", help="Export 78 Gardiner signs (L_0 .. L_8)")
    p_grd.add_argument("--format", choices=["csv", "json"], default="csv")
    p_grd.add_argument("-o", "--output", default="exports/gardiner_78.csv")

    # 3. export-resonances
    p_res = sub.add_parser("export-resonances", help="Export synchronization points up to 333,648")
    p_res.add_argument("--step", type=int, default=1008, help="Tick step (default: 1008, or 504)")
    p_res.add_argument("--format", choices=["csv", "json"], default="csv")
    p_res.add_argument("-o", "--output", default="exports/resonances.csv")

    # 4. tick query
    p_tick = sub.add_parser("tick", help="Inspect exact system state at a given 0-based tick")
    p_tick.add_argument("tick_number", type=int, help="0-based tick index")

    args = parser.parse_args(argv)
    tape = MobiusGlyphTape()
    sync = CycleSynchronizer(tape)

    if args.command == "export-levels":
        _write_output(build_levels_rows(tape), args.format, args.output)
        print(f"Exported 21 levels to {args.output}")
    elif args.command == "export-gardiner":
        _write_output(build_gardiner_rows(), args.format, args.output)
        print(f"Exported 78 Gardiner signs to {args.output}")
    elif args.command == "export-resonances":
        rows = build_resonance_rows(sync, step=args.step)
        _write_output(rows, args.format, args.output)
        print(f"Exported {len(rows)} resonance points to {args.output}")
    elif args.command == "tick":
        state = sync.state_at_tick(args.tick_number)
        print(json.dumps(asdict(state), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
