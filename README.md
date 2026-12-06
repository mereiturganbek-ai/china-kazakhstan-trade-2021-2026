# China–Kazakhstan Trade Relations: Dynamics, Structure and Opportunities (2021–2026)
## MIDTERM 2 — News sentiment component
**Author:** Turganbek Merei (Group 419)  
**Team:** Fatima (trade statistics), Merei (Python and GitHub), Arnur (Power BI and video).

### Dataset
105 distinct English-language news headlines published from 2025-12-06 to 2026-12-06. Each row contains publication date, headline, publisher and source URL. The dataset was manually assembled from web search results; it is a purposive, non-random media sample. Publication dates use the source's displayed date where available. Independent stories on the same event are retained; obvious mirrors and repeated headlines are excluded. The 105 links are grounded in retrieved search results, but not all full article pages could be opened independently. The sample contains 11 Kazakhstan/Central Asia headlines and 94 broader China-economy headlines. Sources include Xinhua, Reuters, AP, The Astana Times and Qazinform; Xinhua accounts for 43/105, so editorial imbalance matters.

### Reproduce the analysis
Python 3 standard library only; no API key, no packages required.
```bash
python sentiment_analysis.py --input news_headlines.csv --output results
```
Or open `China_Trade_Sentiment.ipynb` at https://colab.research.google.com/ (File → Upload notebook), then Runtime → Run all. The notebook contains the source dataset and code; no separate upload is needed. Download its outputs if requested. Local Python execution has been completed; the Google Colab service itself has not been accessed.

### Method
A transparent economic-domain keyword classifier labels positive, negative or neutral framing. Phrase rules address context such as “growth slows” (negative), “snaps record slump” (positive), and “trade surplus” (neutral by itself). Mixed positive/negative headlines are mapped to Neutral with a separate `mixed_flag`. `sentiment_score` = (positive matches – negative matches) / total matches, or zero if no matches. This is a heuristic, not a validated ML model or market prediction; a mixed headline can have a nonzero score. The program validates dates, de-duplicates titles and URLs, checks minimum sample size and runs four tests.

### Results
| Sentiment | Count | Share |
|---|---:|---:|
| Positive | 64 | 60.95% |
| Neutral | 29 | 27.62% |
| Negative | 12 | 11.43% |
| Total | 105 | 100% |

17 headlines contain both positive and negative language. Growth, export expansion and logistics cooperation are visible opportunities; weak domestic demand, factory contraction and trade restrictions are risks. Do not infer bilateral trade values, causality, or public opinion from sentiment. Compare with Fatima's official trade statistics before advising clients. Prioritize value-added exports, diversified market access and efficient logistics; monitor demand and trade barriers.

### Files
- `news_headlines.csv` — raw source table; four columns.
- `news_sentiment.csv` — headline-level results (Power BI fact table).
- `sentiment_summary.csv`, `sentiment_monthly.csv`, `sentiment_by_media.csv`, `sentiment_by_scope.csv` — summary tables.
- `sentiment_analysis.py`, `China_Trade_Sentiment.ipynb` — code and notebook.
- `Merei_News_Analysis.xlsx` — Excel workbook.
- `AI_use_log.csv` — actual AI-assisted steps plus pending team tasks; DAX validation must be completed by Arnur.
- `PowerBI_handoff.md` — import instructions and suggested measures.
- `Merei_Research_Conclusions.docx` — report.

### GitHub submission
Create a repository named `china-kazakhstan-trade-2021-2026` at https://github.com/new. Upload the raw dataset and README as commit 1, then code, result files, report and AI log as commit 2. Invite Fatima and Arnur as collaborators. No repository or commit has been published from this environment. Share the real repository URL after creation. Never claim the pending DAX check has already been performed.
