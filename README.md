# Sales dashboard demo (Arabic, RTL)

[![checks](https://github.com/mohamed-oda245/dashboard-demo/actions/workflows/checks.yml/badge.svg)](https://github.com/mohamed-oda245/dashboard-demo/actions/workflows/checks.yml)

1,800 orders across 12 months turned into a one-page dashboard: 657k revenue, 365 average order, 39% repeat customers, revenue by month, the channel split, the top city and the top five products.

**Live:** https://mohamed-oda245.github.io/dashboard-demo/

Every number on the page is computed from `data/sales.csv` (1,800 rows); `data/sales_raw.csv` is the same data before tidying. Both are downloadable from the page.

Before publishing I re-derived the figures from the CSV rather than trusting the page: total revenue 656,847, average order 364.9, top month 2026-07 at 65.8k, lowest 2026-02 at 42.5k, channels 371k / 198k / 88k, top city Cairo at 139k, and the pieces column is the sum of `qty` per product (322 / 699 / 199 / 829 / 267). All of them match.

That derivation is now a check instead of a one-off. `tests/test_numbers.py` recomputes all 30 of those figures from `data/sales.csv`, confirms the page still prints each one, and fails if the data and the page disagree. GitHub Actions runs it on every push.

Synthetic data, generated for the demo. No real customer records.

Built by [the5vs](https://the5vs-site.vercel.app).
