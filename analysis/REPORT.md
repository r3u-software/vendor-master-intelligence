# Supplier master: fundamental analysis and statistics

Generated from `analysis/stats.json`, `data/entities.csv` and 56 files in `research/`. Rebuild with `python scripts/build_report.py`.

## 1. What the file is

An export of 3,423 records from an ERP supplier master (field names such as `IDSUNO`, `IDSUNM`, `IDSUTY` and `CBEMAL`). Each row is a business, person or code that can be paid. The email column is where remittance advice is sent. The `sendMail` column is empty on every row, so the file records no sends.

| Record class (from the ID prefix) | Rows | Share | Meaning |
|---|---:|---:|---|
| regular | 2,862 | 83.6% | Numbered supplier |
| one off | 187 | 5.5% | ID starts `OF`, probably one-off suppliers (inferred) |
| employee | 305 | 8.9% | ID starts `EMP`, employee expense payees |
| cost centre | 69 | 2.0% | ID starts `Z`, internal cost-centre codes such as service departments |

External suppliers (numbered plus one-off) are **3,049** rows. The rest are internal.

## 2. Can suppliers be reached for remittance advice?

| Contact kind | All rows | External suppliers only |
|---|---:|---:|
| Role mailbox (accounts@, remittance@) | 1,501 (43.9%) | 1,501 (49.2%) |
| Named person | 950 (27.8%) | 945 (31.0%) |
| Consumer mail (Gmail, Bigpond and similar) | 420 (12.3%) | 378 (12.4%) |
| Host-company address | 249 (7.3%) | 3 (0.1%) |
| No email | 303 (8.9%) | 222 (7.3%) |

- Type code 0 has 198 of 585 rows (33.8%) with no email. Type code 2 has 105 of 2,837 (3.7%).
- 378 external supplier rows use consumer mail. For a payee this is also a fraud-control signal: remittance and bank-change emails go to a personal inbox.
- 249 rows use a host-company address; 246 of them are employee rows, which is expected. 42 employee rows use consumer mail.

## 3. Data hygiene

| Check | Result |
|---|---|
| `sendMail` populated | 0 of 3,423 rows |
| Names at the 36-character limit (likely truncated) | 434 |
| Company names appearing more than once | 25 names across 53 rows |
| Mailboxes shared by 2+ company rows | 44 mailboxes covering 96 rows |
| Rows with no phone | 93 |
| Distinct mailbox domains | 2,256 |
| Company-like names grouped into entities | 2,194 entities, 106 with more than one row |

Largest groups by row count:

| Entity | Rows | Mailbox domain |
|---|---:|---|
| Pirtek - Wacol Pty Ltd | 23 | pirtek.com.au |
| AUSTRALIA POST 4737 | 9 | none |
| Cleanaway - Adelaide | 8 | cleanaway.com.au |
| SNAP - ON TOOLS | 8 | snapon.com |
| AI GROUP LIMITED | 4 | aigroup.com.au |
| SWANE'S TRUCK CENTRE | 4 | inlandtruckcentres.com.au |
| JANI - KING MELBOURNE | 4 | janiking.com.au |
| Toyota Material Handling - Wetherill | 4 | tmha.com.au |
| TOTAL TOOLS FERNTREE GULLY | 4 | totaltools.com.au |
| Volvo Commercial Vehicles-Townsville | 4 | volvo.com |
| WESTERN ENVIRONMENTAL (VIC) PTY LTD | 4 | westenv.com.au |
| AUSTRALIA POST 6122226 | 3 | auspost.com.au |
| Seton Australia Pty Ltd | 3 | bradycorp.com |
| MILDURA TRUCK CENTRE | 3 | milduratruck.com.au |
| Snap on Tools (Smithfield) | 3 | none |

Grouping uses the mailbox domain, else the first two meaningful words of the name. It is automatic, so check a group before acting on it.

## 4. What the suppliers do (keyword estimate)

Guessed from words in company names. 1,328 of 2,362 company rows gave no clue, so read this as a floor, not a share.

| Sector guess | Rows |
|---|---:|
| Transport & logistics | 227 |
| Parts, hydraulics & supplies | 179 |
| Electrical & power | 171 |
| Engineering & fabrication | 144 |
| Property, facilities & services | 140 |
| Construction & civil | 83 |
| Government, health & community | 54 |
| Mining & resources | 26 |
| Agriculture & rural | 10 |

## 5. Research coverage

- Profiled companies: **56**, covering **98** source rows (4.1% of company rows).
- Entities profiled: 66 of 2,194 (3.0%).
- The remaining entities are mostly small local trades with little public information. `data/research_backlog.csv` ranks the next 200 by group size, type code and mailbox quality.
- Confidence of the profiles: Medium 31, Good 18, Low 7.

## 6. Fundamentals of the profiled set

Descriptive only. Public figures are third-party estimates in many cases and were not collected for every company, so each statistic states how many companies it rests on.

| Ownership | Companies | Share |
|---|---:|---:|
| Foreign-owned subsidiary or affiliate | 34 | 60.7% |
| Listed company | 6 | 10.7% |
| Unclear or regional group | 4 | 7.1% |
| Franchise network | 4 | 7.1% |
| Subsidiary of a listed Australian group | 3 | 5.4% |
| Private (family or Australian) | 3 | 5.4% |
| Government-owned | 2 | 3.6% |

- Listed on a stock exchange: 6 of 56.
- Employees known for 23 companies: median 1,900, mean 4,921, largest 34,683, smallest 600.
- Revenue (A$ million) known for 11 companies: median 978, largest 23,125, smallest 117.6.

| Sector (profiled) | Companies |
|---|---:|
| Services & facilities | 9 |
| Transport & trucks | 9 |
| Power & electrical | 6 |
| Energy & utilities | 6 |
| Mining & resources | 6 |
| Industrial supply | 5 |
| Filtration & components | 4 |
| Franchise networks | 4 |
| Industrial & engineering | 3 |
| Equipment hire & rental | 3 |
| Parts & distribution | 1 |

## 7. Reading the numbers

- Contact kinds come from rules on the email text. No address was tested or contacted.
- Record classes come from ID prefixes. `OF` as one-off is an inference.
- Fundamentals combine company pages, IBISWorld and similar profiles. Figures from different years should not be added together without care.
- This is business analysis for payment and master-data work. It is not investment advice.
