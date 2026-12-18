<p align="center">
  <a href="https://hawerjamon.github.io/ai-stock-picker/">
    <img src="docs/assets/banner.svg" alt="AI Stock Picker" width="840">
  </a>
</p>

<a href="https://hawerjamon.github.io/ai-stock-picker/">⬆️ Open the AI Stock Picker website</a>
<p align="center">
<img src="https://img.shields.io/badge/python-3.10%2B-3776ab?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/license-MIT-3da639" alt="License">
<img src="https://img.shields.io/badge/deps-stdlib%20only-0f766e" alt="Deps">
</p>

<h1 align="center">AI Stock Picker</h1>

<p align="center"><em>AI stock picker — 5-factor scoring for US stocks, with a one-word why.</em></p>

---

## What it does

- Value 25% · quality 25% · momentum 20% · growth 20% · sentiment 10%
- Ranked markdown table or JSON, with the top driver for each pick
- Bring your own CSV universe — same columns

## Quick start

```bash
git clone https://github.com/hawerjamon/ai-stock-picker
cd ai-stock-picker
python -m ai_stock_picker pick --top 10
```

Sample output:

```text
→ NVDA 77.0 growth · META 75.5 quality · MSFT 72.8 quality
```

## Commands

| Command | What it does |
|---|---|
| `pick --top N [--json] [--csv file]` | rank the bundled universe (or your CSV) |

## FAQ

**How does the AI stock picker rank stocks?** — Weighted factor composite — not a black-box model.

**Do I need an API key?** — No.

**Is this investment advice?** — No — educational use only.

## Disclaimer

Educational and informational use only. Not investment advice.

## Citation

```bibtex
@software{ai-stock-picker,
  title = {AI Stock Picker},
  author = {hawerjamon},
  year = {2026},
  url = {https://github.com/hawerjamon/ai-stock-picker}
}
```

Architecture: `core.py` (pure stdlib) → `__main__.py` (CLI) → `data/` (bundled CSV) → `docs/` (GitHub Pages landing).

Code: https://github.com/hawerjamon/ai-stock-picker

## Markets & indices

The bundled universe covers US AI-related names on the Nasdaq and NYSE; you can swap in your own CSV for S&P 500, Dow Jones Industrial Average, Russell 2000 or Hang Seng Index constituents.

<!-- Last updated: 2026-12-18 -->
