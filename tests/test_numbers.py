"""Check that the numbers printed on the page are the numbers in data/sales.csv.

The README says every figure comes from the CSV and that the figures were
re-derived by hand once. This runs that derivation on every push instead.

Run from the repository root:  python tests/test_numbers.py
"""
import collections
import csv
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "sales.csv"
PAGE = ROOT / "index.html"

FAILS = []


def check(name, got, want):
    ok = got == want
    print(("ok   " if ok else "FAIL ") + name + f": got {got!r}, want {want!r}")
    if not ok:
        FAILS.append(name)


def money(value):
    """Round to the nearest thousand and render the way the page does: 657k."""
    return f"{round(value / 1000)}k"


def main():
    rows = list(csv.DictReader(CSV_PATH.open(encoding="utf-8")))
    page = PAGE.read_text(encoding="utf-8")

    revenue = sum(float(r["revenue"]) for r in rows)
    orders = len(rows)
    customers = collections.Counter(r["customer_id"] for r in rows)
    repeat = sum(1 for n in customers.values() if n > 1)

    by_month = collections.defaultdict(float)
    for r in rows:
        by_month[r["date"][:7]] += float(r["revenue"])
    by_channel = collections.defaultdict(float)
    for r in rows:
        by_channel[r["channel"]] += float(r["revenue"])
    by_city = collections.defaultdict(float)
    for r in rows:
        by_city[r["city"]] += float(r["revenue"])
    pieces = collections.Counter()
    for r in rows:
        pieces[r["product"]] += int(r["qty"])

    top_month = max(by_month, key=by_month.get)
    low_month = min(by_month, key=by_month.get)
    top_city = max(by_city, key=by_city.get)

    # 1. The figures the page prints, recomputed from the CSV.
    check("orders in the file", orders, 1800)
    check("revenue shown as", money(revenue), "657k")
    check("average order shown as", round(revenue / orders), 365)
    check("repeat customers shown as", f"{round(100 * repeat / len(customers))}%", "39%")
    check("top month", top_month, "2026-07")
    check("top month shown as", f"{by_month[top_month] / 1000:.1f}k", "65.8k")
    check("lowest month", low_month, "2026-02")
    check("lowest month shown as", f"{by_month[low_month] / 1000:.1f}k", "42.5k")
    check("top city", top_city, "القاهرة")
    check("top city shown as", money(by_city[top_city]), "139k")

    # 2. The channel split and the pieces column, by name.
    for channel, want in (("متجر إلكتروني", "371k"), ("واتساب", "198k"), ("فرع", "88k")):
        check(f"channel {channel}", money(by_channel[channel]), want)
    for product, want in (("P-01", 699), ("P-02", 829), ("P-03", 322), ("P-04", 267), ("P-05", 199)):
        check(f"pieces {product}", pieces[product], want)

    # 3. The page itself carries those strings, so page and data cannot drift apart.
    for literal in ("657k", "365", "39%", "1,800", "139k", "371k", "198k", "88k", "66k", "42.5"):
        check(f"page shows {literal}", literal in page, True)

    # 4. The bar chart on the page has one bar per month and the bars are in month order.
    labels = re.findall(r"text-anchor='middle'>(\d\d)</text>", page)
    check("bars on the chart", len(labels), 12)
    check("bars in month order", labels, [f"{m:02d}" for m in range(1, 13)])

    print()
    if FAILS:
        print(f"{len(FAILS)} check(s) failed: {', '.join(FAILS)}")
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
