# Supplier master: fundamental analysis and statistics

Generated from `analysis/stats.json`, `data/entities.csv` and 70 files in `research/`. Rebuild with `python scripts/build_report.py`.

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

- Profiled companies: **70**, covering **121** source rows (5.1% of company rows).
- Entities profiled: 80 of 2,194 (3.6%).
- By tier: 56 large or national names, 14 small and mid-size companies (the tier that matters most for new clients).
- Every other entity is listed with a fit score in `data/entities_ranked.csv` (2,194 rows). They are classified from the file only, not web-researched.
- The remaining entities are mostly small local trades with little public information. `data/research_backlog.csv` ranks the next 200 by group size, type code and mailbox quality.
- Confidence of the profiles: Medium 40, Good 19, Low 11.

## 6. Fundamentals of the profiled set

Descriptive only. Public figures are third-party estimates in many cases and were not collected for every company, so each statistic states how many companies it rests on.

| Ownership | Companies | Share |
|---|---:|---:|
| Foreign-owned subsidiary or affiliate | 34 | 48.6% |
| Private (family or Australian) | 15 | 21.4% |
| Listed company | 6 | 8.6% |
| Subsidiary of a listed Australian group | 5 | 7.1% |
| Unclear or regional group | 4 | 5.7% |
| Franchise network | 4 | 5.7% |
| Government-owned | 2 | 2.9% |

- Listed on a stock exchange: 6 of 70.
- Employees known for 23 companies: median 1,900, mean 4,921, largest 34,683, smallest 600.
- Revenue (A$ million) known for 11 companies: median 978, largest 23,125, smallest 117.6.

| Sector (profiled) | Companies |
|---|---:|
| Transport & trucks | 16 |
| Services & facilities | 10 |
| Mining & resources | 7 |
| Power & electrical | 6 |
| Energy & utilities | 6 |
| Industrial supply | 6 |
| Filtration & components | 4 |
| Equipment hire & rental | 4 |
| Parts & distribution | 4 |
| Franchise networks | 4 |
| Industrial & engineering | 3 |

## 7. Small and mid-size companies

These are the companies most likely to become clients of a small software team. For each, the profile lists how the business works and where software could help. The opportunity notes are inferences from public descriptions, not statements by the companies.

| Company | Size | Sector | HQ | Confidence |
|---|---|---|---|---|
| [Bicknells Transport](../research/bicknells-transport.md) | Small | Transport & trucks | Goulburn Valley VIC | Low |
| [CBC Australia (Consolidated Bearing Co)](../research/cbc-australia-consolidated-bearing-co.md) | Mid-size | Industrial supply | Australia-wide | Medium |
| [CMV Truck & Bus](../research/cmv-truck-bus.md) | Mid-size | Transport & trucks | Victoria (Derrimut and seven other sites) | Medium |
| [Followmont Transport](../research/followmont-transport.md) | Large | Transport & trucks | Brisbane QLD | Good |
| [Golding Contractors](../research/golding-contractors.md) | Mid to large | Mining & resources | Queensland | Medium |
| [Hallam Truck Centre](../research/hallam-truck-centre.md) | Mid-size | Transport & trucks | Hallam VIC | Medium |
| [HoseCo Australia](../research/hoseco-australia.md) | Small to mid-size | Parts & distribution | Midvale WA | Low to medium |
| [Hydrosteer](../research/hydrosteer.md) | Small to mid-size | Parts & distribution | Bayswater and Laverton North VIC | Medium |
| [Inland Truck Centres](../research/inland-truck-centres.md) | Mid-size | Transport & trucks | Dubbo NSW (head office) | Low to medium |
| [JJ's Waste & Recycling](../research/jj-s-waste-recycling.md) | Mid-size | Services & facilities | Brisbane QLD and Victoria | Medium |
| [MTQ Engine Systems](../research/mtq-engine-systems.md) | Mid-size | Parts & distribution | Australia-wide (head office Victoria) | Medium |
| [Membrey's Transport & Crane Hire](../research/membrey-s-transport-crane-hire.md) | Small to mid-size | Equipment hire & rental | Dandenong South VIC | Medium |
| [Network Transport Services](../research/network-transport-services.md) | Small to mid-size | Transport & trucks | Clayton VIC | Low |
| [Ross Transport (R & A Ross)](../research/ross-transport-r-a-ross.md) | Mid-size | Transport & trucks | Port Kembla NSW | Medium |

Recurring themes in the opportunity notes (count of mentions):

| Theme | Mentions |
|---|---:|
| Tracking (parts, jobs, deliveries) | 7 |
| Quoting and ordering | 3 |
| Duplicate or merged vendor records | 3 |
| Compliance and maintenance records | 3 |
| Scheduling and job status | 3 |
| Remittance contact per group | 2 |
- Contact kinds come from rules on the email text. No address was tested or contacted.
- Record classes come from ID prefixes. `OF` as one-off is an inference.
- Fundamentals combine company pages, IBISWorld and similar profiles. Figures from different years should not be added together without care.
- This is business analysis for payment and master-data work. It is not investment advice.
