# Contributing

## Add a company profile
1. Pick an open row in `data/research_backlog.csv` and put your name in `claimed_by` (open a small PR or an issue).
2. Copy any file in `research/` to `research/<company-slug>.md`.
3. Fill the front matter (`rows` are the source-file row numbers from the backlog) and the sections.
4. Every claim needs a source link. Say so when a figure is an estimate, and give a confidence note.
5. Run `python scripts/build_report.py` and commit the regenerated files.
6. Open a pull request.

## Rules
- No emails, phone numbers, supplier numbers, bank details or personal names of individuals.
- Do not commit the raw spreadsheet.
- Record what you could not find. Do not guess.
- Keep the wording plain. State facts, mark inferences.

## Ideas
Park new ideas as issues. Work one project at a time.
