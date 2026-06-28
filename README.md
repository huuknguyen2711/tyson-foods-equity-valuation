# Tyson Foods (TSN) Equity Valuation Project
## Quick Access

- [Full Equity Valuation Report](reports/tyson_equity_investment_report.pdf)
- [Excel Valuation Model](data/tyson_equity_valuation_model.xlsx)
- [Python Valuation Summary Code](src/valuation_summary.py)
- [Valuation Output Chart](outputs/valuation_summary.png)
- [Project Notes and Resume Bullets](PROJECT_NOTES.md)

## 10-Second Summary

This project evaluates Tyson Foods (NYSE: TSN) using DCF valuation, WACC, CAPM, Gordon Growth Model, relative valuation, and risk analysis.

The project estimated a target price of **$95.17** compared to a current price of **$61.24** at the time of analysis, resulting in a **Buy recommendation**.

Key skills demonstrated include financial modeling, equity research, valuation analysis, Excel modeling, Python summary generation, and investment thesis writing.
## Project Overview

This project evaluates **Tyson Foods, Inc. (NYSE: TSN)** using a combination of absolute valuation, relative valuation, and fundamental business analysis.

The model estimates an intrinsic value for Tyson Foods based on discounted cash flow assumptions, WACC, CAPM, dividend-based cost of equity, cost of debt, and comparable-company multiples. The final recommendation in the report is **Buy**, with a target price of **$95.17** compared with a current stock price of **$61.24** at the time of analysis.

> Educational project only. This is not investment advice.

## Key Valuation Methods

- **Discounted Cash Flow (DCF)** valuation
- **WACC** calculation using cost of equity and after-tax cost of debt
- **CAPM** cost of equity estimate
- **Gordon Growth Model / Dividend Discount Model**
- **Cash Flow to Equity** payout approach
- **Relative valuation** using P/E and EV/EBIT multiples
- **Scenario analysis** using bear, base, and bull cases
- **Qualitative analysis** including SWOT, Porter's Five Forces, ESG risks, and market risks

## Key Output Summary

| Metric | Result |
|---|---:|
| Company | Tyson Foods |
| Ticker | TSN |
| Recommendation | Buy |
| Current Stock Price | $61.24 |
| Target Price | $95.17 |
| Implied Upside | 55.4% |
| Base Case WACC | 7.04% |
| Long-Term Growth Rate | 1.00% |
| Implied Equity Value | $33.87B |

## Repository Structure

```text
.
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── tyson_equity_valuation_model.xlsx
├── reports/
│   ├── tyson_equity_investment_report.docx
│   └── tyson_equity_investment_report.pdf
├── src/
│   └── valuation_summary.py
└── outputs/
    ├── valuation_summary.json
    └── valuation_summary.png
```

## How to Run the Code

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Run the valuation summary script:

```bash
python src/valuation_summary.py
```

The script reads key valuation outputs from the Excel workbook and creates:

- `outputs/valuation_summary.json`
- `outputs/valuation_summary.png`

## Project Files

### `data/tyson_equity_valuation_model.xlsx`

Full Excel valuation model including:

- Gordon Model
- Cash Flow to Equity
- CAPM
- Cost of Debt
- WACC
- Balance Sheet
- Income Statement
- Cash Flow Statement
- Absolute Valuation
- Relative Valuation

### `reports/tyson_equity_investment_report.pdf`

Final written investment report explaining:

- Business description
- Industry overview
- Competitive positioning
- Financial analysis
- Valuation approach
- Risk analysis
- ESG analysis
- Final recommendation

### `src/valuation_summary.py`

Small Python utility that extracts major model outputs and exports a clean summary chart and JSON file.

## Skills Demonstrated

- Equity research and investment analysis
- Financial statement analysis
- DCF valuation
- WACC and CAPM modeling
- Relative valuation
- Scenario analysis
- Excel financial modeling
- Python project organization
- Investment report writing

## Important Note About Excel Formula Values

The Python script uses cached Excel values from the workbook. If any formula-based values appear blank, open the workbook in Excel or Google Sheets, save it again, and rerun the script.

## Disclaimer

This project is for academic and portfolio purposes only. It does not represent financial advice, a recommendation to buy or sell securities, or professional investment research.
