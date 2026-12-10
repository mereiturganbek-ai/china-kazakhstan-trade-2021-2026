# Silk Road | Kazakhstan × China — Midterm 2

**Group 419** — Raiymbek Arnur, Kuanysh Fatima, Turganbek Merei.  
**Research question:** How did Kazakhstan–China trade change across 2020–2025 and comparable January–September 2026, what products and partner patterns matter, and what opportunities and risks should a Kazakhstani trading company monitor?

## Open and reproduce
1. Extract the entire archive (do not open a PBIP inside WinRAR). Open `KZ_China_Trade_Midterm2000.pbip` in current Power BI Desktop on Windows.
2. Click **Refresh** and wait for all tables to load. The Excel and news CSV snapshots are embedded in M using Binary.FromText; no original absolute file path or internet connection is required for import. The original snapshots are also in `data/`. No cache.abf is included. Reopen the project and verify all visuals before submitting; this Linux preparation cannot run Power BI Desktop.
3. On page 01 select 2025; inspect trade KPI, then scroll down to Media Intelligence (Fit to width if useful). Page 02: 2025 HS structure and Decomposition Tree. Page 03: 2025 ranking/share, Key Influencers over full-year 2020–2025. Save as PBIX; export PDF in Power BI.
4. To reproduce Python: `python analysis/sentiment.py data/news_headlines.csv analysis/results` (Python 3, standard library). The supplied notebook can also be run in Jupyter/Colab. Local code execution reproduced all 105 output rows exactly. No Colab execution is claimed.

## Sources
- Bureau of National Statistics of Kazakhstan: https://stat.gov.kz/ru/industries/economy/foreign-market/spreadsheets/ (annual total and country trade; source tables in data/; workbook records release versions).
- UN Comtrade: https://comtradeplus.un.org/ (Kazakhstan reporter, China partner, HS product chapters; raw export supplied in data/).
- News: 105 English-language headlines, actual dates 2025-12-08 to 2026-12-03; individual source URLs in `data/news_headlines.csv`. Not a random sample; some full articles could not be opened by original researcher. 11 relate directly to Kazakhstan/Central Asia, 94 to wider China/global trade. 43 are Xinhua. Headlines only, no full articles.

## Findings
- 2025 BNS bilateral trade: export 15.19601bn, import 18.97026bn; turnover 34.16627bn, deficit 3.77425bn. YoY 13.2923%; China share 23.6183% (34.16627 / 144.66046bn). China ranks first in supplied 2025 country data. Annual comparison uses full years only; 2026 YTD cannot be compared with the whole of 2025.
- 2025 UN Comtrade: exports concentrated in ores, fuels, inorganic chemicals and copper; machinery, vehicles and electrical equipment dominate imports. Use HS data for composition rather than silently replacing BNS totals; 2023–24 source totals differ.
- Sentiment: 64 positive (60.95%), 29 neutral (27.62%), 12 negative (11.43%). 17 mixed. Rule-based framing is not public opinion, and no sentiment/trade causal relation is asserted.
- Key Influencers: prior visual showed EAEU association, 2.43×; that was a prior selection, not a guaranteed refreshed result. Recheck with final 2020–2025 full-year filters. Threshold 100m USD per country-year-direction record is an analytical definition, not an official classification.

## Model and AI
Three trade facts share Dim_Year, Dim_Period, Dim_Flow (9 single-direction 1:* relationships). The independent News fact has a different observation unit and date scope; it is intentionally disconnected to avoid false filtering. See `AI_use_log_combined.csv`, screenshots in `evidence/`, and TMDL M/DAX definitions. Actual error evidence: footer conversion in M; malformed SVG output from a DAX expression. Final file modifications are AI-assisted and must be tested in Desktop.

## GitHub and submission
Commit the project definitions, README, small datasets, Python and evidence; exclude `.pbi/cache.abf` and localSettings. Each participant must personally make at least two commits. Repository access and commit counts have not been verified. Do not claim the attached static PDF is a native Power BI export; export the actual report after opening. See `FINAL_CHECK_RU.txt` and the demo script.
