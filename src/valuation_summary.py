"""Create a clean valuation summary from the Tyson Foods equity valuation model.

This script is intentionally small and recruiter-friendly. It extracts the major
outputs from the Excel workbook and exports a JSON summary plus a simple chart.

Run from the project root:
    python src/valuation_summary.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
from openpyxl import load_workbook


PROJECT_ROOT = Path(__file__).resolve().parents[1]
WORKBOOK_PATH = PROJECT_ROOT / "data" / "tyson_equity_valuation_model.xlsx"
OUTPUT_DIR = PROJECT_ROOT / "outputs"


def as_float(value: Any) -> float | None:
    """Safely convert Excel cell values into floats."""
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        cleaned = value.replace("$", "").replace(",", "").replace("%", "").strip()
        try:
            return float(cleaned)
        except ValueError:
            return None
    return None


def pct(value: float | None) -> float | None:
    """Convert decimal percentages to regular percent values."""
    return None if value is None else value * 100


def load_summary() -> dict[str, Any]:
    """Load key valuation outputs from the workbook."""
    if not WORKBOOK_PATH.exists():
        raise FileNotFoundError(f"Workbook not found: {WORKBOOK_PATH}")

    # data_only=True reads cached formula outputs saved by Excel.
    wb = load_workbook(WORKBOOK_PATH, data_only=True)

    valuation = wb["Absolute Valuation"]
    wacc = wb["WACC"]

    current_price = 61.24
    target_price = as_float(valuation["B23"].value)
    implied_upside = None
    if target_price is not None:
        implied_upside = (target_price / current_price - 1) * 100

    summary = {
        "company": "Tyson Foods",
        "ticker": "TSN",
        "recommendation": "Buy",
        "current_stock_price": current_price,
        "target_price": target_price,
        "implied_upside_percent": implied_upside,
        "base_case_wacc_percent": pct(as_float(valuation["B3"].value)),
        "average_wacc_percent": pct(as_float(wacc["B25"].value)),
        "long_term_growth_percent": pct(as_float(valuation["B4"].value)),
        "enterprise_value_millions": as_float(valuation["B21"].value),
        "implied_equity_value_millions": as_float(valuation["B22"].value),
        "scenario_prices": {
            "bear_case": as_float(valuation["N10"].value),
            "base_case": as_float(valuation["N11"].value),
            "bull_case": as_float(valuation["N12"].value),
        },
    }

    return summary


def save_json(summary: dict[str, Any]) -> Path:
    """Save the summary dictionary as JSON."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    output_path = OUTPUT_DIR / "valuation_summary.json"
    output_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return output_path


def save_chart(summary: dict[str, Any]) -> Path:
    """Create a simple chart comparing current price and valuation scenarios."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    scenario_prices = summary["scenario_prices"]
    labels = ["Current Price", "Bear Case", "Base Case", "Bull Case"]
    values = [
        summary["current_stock_price"],
        scenario_prices["bear_case"],
        scenario_prices["base_case"],
        scenario_prices["bull_case"],
    ]

    if any(value is None for value in values):
        raise ValueError(
            "One or more valuation values are missing. Open the Excel workbook, "
            "save it, and rerun this script so formula outputs are cached."
        )

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(labels, values)
    ax.set_title("Tyson Foods Valuation Summary")
    ax.set_ylabel("Price per Share ($)")
    ax.bar_label(ax.containers[0], fmt="$%.2f")
    fig.tight_layout()

    output_path = OUTPUT_DIR / "valuation_summary.png"
    fig.savefig(output_path, dpi=200)
    plt.close(fig)
    return output_path


def main() -> None:
    summary = load_summary()
    json_path = save_json(summary)
    chart_path = save_chart(summary)

    print("Valuation summary exported successfully.")
    print(f"JSON: {json_path}")
    print(f"Chart: {chart_path}")


if __name__ == "__main__":
    main()
