import argparse, json
from .core import load, pick

def main(argv=None):
    p = argparse.ArgumentParser(prog="ai-stock-picker")
    sub = p.add_subparsers(dest="cmd")
    k = sub.add_parser("pick", help="rank the bundled US stock universe")
    k.add_argument("--top", type=int, default=10)
    k.add_argument("--json", action="store_true")
    k.add_argument("--csv", type=str, default=None)
    a = p.parse_args(argv)
    if a.cmd == "pick":
        rows = pick(load(a.csv))[: a.top]
        if a.json:
            print(json.dumps(rows, indent=2))
        else:
            print("| # | Ticker | Name | Score | Why |")
            print("|---|--------|------|-------|-----|")
            for r in rows:
                print("| %s | %s | %s | %s | %s |" % (r["rank"], r["ticker"], r["name"], r["score"], r["why"]))
    else:
        p.print_help()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
