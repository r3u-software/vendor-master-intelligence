# Vendor master intelligence

Analysis and company research for an ERP supplier master export (3,423 records, Australia).
It answers three questions: who is in the file, how reachable are they for remittance advice,
and what do the larger companies do and how are they owned.

**Dashboard:** open `docs/index.html` (or enable GitHub Pages on the `docs/` folder).
**Report:** [analysis/REPORT.md](analysis/REPORT.md)

## What is here

| Path | What it holds |
|---|---|
| `research/*.md` | One profile per researched company (about 200 so far): what they do, size, ownership, how they operate, sources, confidence |
| `data/accounts_sanitized.csv` | All 3,423 rows by row number, kind and contact quality. No emails, phones or supplier numbers |
| `data/entities_ranked.csv` | Every company-like entity (2,194) ranked by fit score, marked researched or classified only |
| `data/entities.csv` | Company-like rows grouped into about 2,200 entities |
| `data/profiled_companies.csv` | Fundamentals of the researched companies |
| `data/research_not_found.csv` | Companies searched where nothing reliable turned up. They stay in the directory with that status |
| `data/research_backlog.csv` | The next 200 entities to research, ranked. Claim one in the `claimed_by` column |
| `analysis/` | `REPORT.md` and `stats.json` |
| `scripts/` | `analyze.py` and `build_report.py` |
| `docs/` | The static dashboard |

## Coverage, honestly

- About 411 companies are researched (399 profile files in `research/`), plus 168 companies searched with nothing reliable found (`data/research_not_found.csv`). About 1,615 are not yet searched. Research runs in batches of 30 to 50 by rank, limited by the web search budget; see `data/entities_ranked.csv` for each company's status.
- Every other company is listed in `data/entities_ranked.csv` and on the dashboard, classified from the file only (not web-researched).
- Next: more small and mid-size companies from `data/research_backlog.csv`.
- The other entities are mostly small local suppliers. They are classified from the file only (kind, contact quality, sector keywords).
- Company figures come from public pages and third-party estimates (IBISWorld and similar), and may be dated. Each profile has its sources and a confidence note.
- Mapping a row to a company is inferred from name and email domain.

## Privacy

The raw spreadsheet is **not** in this repository and must never be committed (`.gitignore` blocks `*.xlsx`).
Published data has no email addresses, phone numbers or supplier numbers. Employee-expense payees and individuals are withheld by name.
Only business mail domains are shown.

## Run it

```
pip install -r requirements.txt
python scripts/analyze.py path/to/export.xlsx   # needs the private raw file
python scripts/build_report.py                  # needs only this repo
```

After editing or adding a file in `research/`, run `build_report.py` to refresh the CSVs and report.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: pick a row from the backlog, copy a profile in `research/`, fill it in with sources, open a pull request.

Research is business analysis, not investment advice.

## The build, visualised

The dashboard (`docs/index.html`, section "The build") shows the recommended Vendor Contact Health Check as a workflow, a swim-lane of who does what, the six rules with counts on the real file, a clickable prototype, three screen mock-ups and a 5-week timeline. It also shows a second track (a Job and Parts Tracker for small and mid-size clients) with its workflow and a mock-up board using invented sample jobs.
