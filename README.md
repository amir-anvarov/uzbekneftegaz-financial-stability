# Financial Stability of Uzbekneftegaz JSC (2021–2024)

**Analysis and Assessment of the Financial Stability of an Oil and Gas Enterprise**
Bachelor's thesis — case study of Uzbekneftegaz JSC

- **Author:** Amir Anvarov (group UEE-22-07)
- **University:** Branch of the University of Oil and Gas (NRU) named after I.M. Gubkin, Tashkent
- **Supervisor:** Assoc. Prof. Olga E. Otto
- **Year:** 2026
- **Interactive presentation:** https://amir-anvarov.github.io/thesis/financial-stability.html
- **Personal website:** https://amir-anvarov.github.io/

## Overview

Financial stability determines solvency, competitiveness and investment
attractiveness. Following Presidential Decree No. PP-4664 of 04.04.2020 on
priority measures to raise the financial stability of the oil and gas
industry, this thesis analyses Uzbekneftegaz JSC over 2021–2024: revenue
structure by segment, balance-sheet structure, liquidity groups and ratios,
financial-stability indicators, and the five-factor Altman Z-score model.
It closes with three proposed measures and their modelled combined effect.

**Goal:** practical recommendations to strengthen the financial stability of
Uzbekneftegaz JSC.

**Tasks:** (1) theory and indicator system; (2) comprehensive analysis of
financial condition, 2021–2024; (3) key influencing factors; (4) practical
recommendations based on the findings.

## Methodology

The thesis combines three complementary approaches:

- **Absolute indicators** — own working capital and own/long-term/short-term
  funding sources versus inventories, summarised by the three-component
  stability type S (Uzbekneftegaz is mainly S(0;0;1), unstable; temporarily
  S(0;1;1) in 2023).
- **Relative indicators** — autonomy (norm >0.50), financial leverage
  (<0.70), manoeuvrability, liquidity ratios (current 1–2, quick 0.8–1,
  absolute 0.1–0.4) and the A1–A4 / P1–P4 balance-liquidity grouping.
- **Integral assessment** — Altman's five-factor model: K1 net working
  capital/assets, K2 net profit/assets, K3 profit before tax/assets,
  K4 equity/liabilities, K5 revenue/assets. Z < 1.23 is the crisis zone,
  1.23–2.90 the grey zone, Z >= 2.90 the stable zone.

Calculations are based on Uzbekneftegaz consolidated financial statements
for 2021–2024.

## Key findings

- Four industry factors drive the results: regulated gas tariffs alongside
  market-priced refined products; a currency mismatch (mostly
  foreign-currency debt vs mainly som revenue — 93.1% domestic in 2024, net
  USD exposure −54,805 bln UZS); high capital intensity; and 99.9% state
  ownership, which both supports (976 bln UZS recapitalisation in Aug 2024)
  and constrains the company.
- Total revenue grew 20,716 → 28,321 bln UZS (+36.7%), led by refined oil &
  gas products (share 46.4% → 53.5%, +57.5%); gas sales were volatile under
  tariff regulation (8,130 → 9,587, related-party share 29% → 20%), while
  gas transportation collapsed 329 → 85 bln UZS (−74.2%).
- Non-current assets grew 101,125 → 125,860 bln UZS (+24.5%), mainly
  investments in joint ventures/associates (21,148 → 46,657, 34.1% of the
  balance in 2024); cash fell 2,217 → 1,283 bln UZS.
- Debt shifted to the short term: loans due within one year rose from 16.2%
  to 32.8% of loans, loans over five years fell from 46.8% to 3.5%; current
  liabilities grew +57.2%. Sub-investment ratings (Fitch BB−, S&P B+) raise
  refinancing cost.
- Own working capital stayed deeply negative (−43,934 → −59,183 bln UZS)
  because non-current assets grew faster than equity (57,191 → 66,677);
  autonomy fell 0.51 → 0.488 (below the 0.50 norm) and leverage rose
  0.96 → 1.05.
- Liquidity weakened by 2024 (current 0.42, quick 0.26, absolute 0.09); no
  absolute-liquidity condition held in any year. The 2023 improvement was
  temporary (related-party loans, indemnification asset, held-for-sale
  assets). Receivables quality limits cash: 725 bln UZS was overdue over
  90 days in 2024.
- Altman Z was 0.85 (2021), 0.73 (2022), 0.60 (2023) and 0.73 (2024) —
  always in the crisis zone below 1.23, dragged down by negative net
  working capital (K1) and weak asset profitability (K2, K3).

## Proposed measures

| Measure | Volume | Expected effect |
|---|---|---|
| Receivables factoring (via NBU, 90% advance, 6.3% commission) | 1,604 bln UZS | Net inflow 1,502.9 bln UZS; fewer cash gaps |
| Loan prolongation (1–2 yr → 3–5 yrs, 5.98% p.a.) | 7,794 bln UZS | Keeps cash in turnover, avoids 2025–2026 maturity cliff; annual interest ≈466 bln UZS |
| Recapitalisation (additional state contribution) | 2,000 bln UZS | Equity 66,677 → 68,677; autonomy ≈0.50; leverage ≈1.02 |

Modelled combined effect: absolute liquidity 0.09 → 0.23 (enters the norm),
quick liquidity 0.26 → 0.39, current liquidity 0.42 → 0.66, autonomy
0.488 → 0.503, financial leverage 1.05 → 1.02. The stability type remains
S(0;0;1) and own working capital stays negative (−57,183 bln UZS): the
measures reduce financial tension rather than fully restoring stability.

## Repository structure

```
.
├── README.md
├── analysis.py            # reads data/, computes indicators, saves charts
├── requirements.txt
├── data/
│   ├── revenue_by_segment.csv   # revenue by segment, 2021–2024, bln UZS + shares
│   ├── balance_structure.csv    # assets/liabilities structure, % of balance
│   ├── liquidity_ratios.csv     # current/quick/absolute ratios vs norms
│   ├── altman_z.csv             # Altman Z-score vs 1.23 critical level
│   ├── key_figures.csv          # headline indicators, 2021 vs 2024
│   ├── measures.csv             # three proposed measures
│   └── measures_effect.csv      # modelled before/after effect
└── figures/               # charts generated by analysis.py
```

## How to run

```bash
pip install -r requirements.txt
python analysis.py
```

The script prints the computed indicators (revenue shares and growth,
liquidity vs norms, Z-score zone, balance structure, measures effect) and
saves charts to `figures/`:

- `revenue_by_segment.png` — stacked revenue by segment
- `liquidity_ratios.png` — liquidity ratios against normative lower bounds
- `altman_z.png` — Z-score against the 1.23 critical level
- `balance_structure.png` — assets and liabilities structure
- `measures_effect.png` — before/after effect of the proposed measures

## Data note

Data and causal explanations are taken from the full thesis text
(60 pages, 27 tables), based on Uzbekneftegaz JSC consolidated financial
statements for 2021–2024. Values are in
billion Uzbek som (bln UZS) unless stated otherwise. Segment revenues may
not sum exactly to reported totals due to rounding in the source slides.
