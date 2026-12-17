<p align="center">
  <a href="https://hawerjamon.github.io/ai-stock-picker/">
    <img src="docs/assets/banner.svg" alt="AI Stock Picker" width="840">
  </a>
</p>

<a href="https://hawerjamon.github.io/ai-stock-picker/">⬆️ Open the AI Stock Picker website</a>

# AI Stock Picker — Factor Scoring CLI for US Stocks

> An **AI stock picker** you can audit: five factor scores in, a ranked shortlist with a one-word "why" out.

## What it does
- Scores a bundled 12-name US universe on value (25%), quality (25%), momentum (20%), growth (20%), sentiment (10%).
- Outputs a ranked markdown table or JSON, with the top driver for each pick.
- Swap in your own CSV to score any universe.

## Quick start
```bash
python -m ai_stock_picker pick --top 10
python -m ai_stock_picker pick --top 5 --json
```

## FAQ
**How does the AI stock picker rank stocks?** — Weighted factor composite, not a black-box model; the `why` column names the dominant factor.
**Do I need an API key?** — No.
**Is this investment advice?** — No.

## Disclaimer
Educational and informational use only. Not investment advice.
