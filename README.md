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

## Prospecting views

The dashboard is for finding which researched companies could buy a software, website or automation service. It has:

- **The pipeline:** the flow from research to a paying client, who does what, eight standard services with previews, ways to get paid, and a pitch calculator.
- **Prospects:** every researched company with a suggested service, a priority score and the reason from its profile. It has a top-ten list, a pipeline board (saved in your browser only), filters and a shortlist CSV with no contact details.
- **Analytics:** charts for research coverage, priority, size, evidence quality, services, industries and states.
- **Team plan:** a tick-box plan from first call to purchase or subscription.
- **Quick search:** press Ctrl+K to jump to a company or view. A company window can create a pitch brief to copy.

The suggested service, band and score come from simple keyword rules in `scripts/pitch.py` applied to the public research. They sort a call list and must be tested on discovery calls. Build-time and recurring-income notes are rough estimates and no market prices were researched. The supplier names come from a company's supplier master, so check that your company allows using it to find prospects, and check marketing-email rules before contacting anyone.
