"""Build US household food insecurity from USDA Economic Research Service (ERS) chart workbooks, kept in archive/:
  ers-food-security-trends.xlsx          https://www.ers.usda.gov/media/6990/trends.xlsx (2001-2024)
  ers-food-insecurity-by-household.xlsx  https://www.ers.usda.gov/media/6987/insecurity.xlsx (2023 and 2024)
Estimates from the Current Population Survey Food Security Supplement, per cent of US households.
Writes data/trends.csv and data/by-household-type.csv. Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent


def rows(name):
    ws = openpyxl.load_workbook(ROOT / "archive" / name, data_only=True).active
    return [r for r in ws.iter_rows(values_only=True) if any(c is not None for c in r)]


def main():
    t = rows("ers-food-security-trends.xlsx")
    assert str(t[1][0]) == "Year" and str(t[1][1]).startswith("Food insecurity") and str(t[1][2]).startswith("Very low food security"), t[1]
    trends = [[int(r[0]), f"{float(r[1]):g}", f"{float(r[2]):g}"] for r in t[2:] if str(r[0]).strip().isdigit()]
    assert trends[0][0] == 2001 and [x[0] for x in trends] == list(range(2001, trends[-1][0] + 1)), trends[:2]
    with open(ROOT / "data" / "trends.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "food_insecure_pct", "very_low_food_security_pct"])
        w.writerows(trends)
    h = rows("ers-food-insecurity-by-household.xlsx")
    assert str(h[1][2]).endswith("2023") and str(h[1][3]).endswith("2024"), h[1]
    out = []
    for r in h[2:]:
        if r[2] is None or str(r[0]).startswith(("Note", "Source")):
            continue
        group = " ".join(str(r[0]).replace("referece", "reference").split())
        out.append([group, " ".join(str(r[1]).split()), f"{float(r[2]):g}", f"{float(r[3]):g}", f"{float(r[4]):g}",
                    "yes" if str(r[5]).strip().lower() == "yes" else "no"])
    assert len(out) > 25 and out[0][1] == "All households", out[:1]
    with open(ROOT / "data" / "by-household-type.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["characteristic_type", "characteristic", "food_insecure_pct_2023", "food_insecure_pct_2024", "change_points", "significant_change"])
        w.writerows(out)
    print(f"trends {trends[0][0]}-{trends[-1][0]}; {len(out)} household groups")


if __name__ == "__main__":
    main()
