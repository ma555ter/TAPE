import argparse, csv, json, os
from dataclasses import asdict
from src.core.tape import MobiusGlyphTape
from src.core.cycles import CycleSynchronizer
from src.core.gardiner import LEVEL_SIGN_REGISTRY
from src.visualizer import export_mobius_html

def _write_output(rows, fmt, output_path):
    parent = os.path.dirname(output_path)
    if parent: os.makedirs(parent, exist_ok=True)
    if fmt == "json":
        with open(output_path, "w", encoding="utf-8") as f: json.dump(rows, f, ensure_ascii=False, indent=2)
    elif fmt == "csv":
        if not rows: return
        with open(output_path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    else: raise ValueError(fmt)

def main(argv=None):
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="command", required=True)
    for c, d in [("export-levels","exports/levels.csv"),("export-gardiner","exports/gardiner_78.csv"),("export-resonances","exports/resonances.csv")]:
        sp = sub.add_parser(c)
        sp.add_argument("--format", choices=["csv","json"], default="csv")
        sp.add_argument("-o", "--output", default=d)
        if c == "export-resonances": sp.add_argument("--step", type=int, default=1008)
    sh = sub.add_parser("export-html")
    sh.add_argument("-o", "--output", default="exports/mobius_tape.html")
    st = sub.add_parser("tick")
    st.add_argument("tick_number", type=int)
    args = p.parse_args(argv)
    tape = MobiusGlyphTape()
    sync = CycleSynchronizer(tape)
    if args.command == "export-levels":
        _write_output([{"index":l.index,"label":l.label,"formula":l.formula,"nodes":l.nodes,"range_start":l.node_range[0] if l.node_range else None,"range_end":l.node_range[1] if l.node_range else None,"cumulative":l.cumulative} for l in tape.levels], args.format, args.output)
    elif args.command == "export-gardiner":
        _write_output([{"level":f"L_{k}","index":s.index,"triad":s.triad,"code":s.gardiner_code,"glyph":s.glyph,"translit":s.transliteration,"meaning":s.meaning_ru} for k,v in LEVEL_SIGN_REGISTRY.items() for s in v], args.format, args.output)
    elif args.command == "export-resonances":
        _write_output([{"tick":r.tick,"orientation":r.orientation,"polarity":r.reading_polarity,"node":r.pyramid_node,"level":r.level_label,"offset":r.local_offset,"code":r.hieroglyph.gardiner_code if r.hieroglyph else "","glyph":r.hieroglyph.glyph if r.hieroglyph else ""} for t in range(0, sync.ABSOLUTE_PERIOD+1, args.step) for r in [sync.state_at_tick(t)]], args.format, args.output)
    elif args.command == "export-html":
        export_mobius_html(args.output, tape)
    elif args.command == "tick":
        print(json.dumps(asdict(sync.state_at_tick(args.tick_number)), ensure_ascii=False, indent=2))

if __name__ == "__main__": main()
