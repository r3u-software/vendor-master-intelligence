# Supplier master: fundamental analysis and statistics

Generated from `analysis/stats.json`, `data/entities.csv` and 262 files in `research/`. Rebuild with `python scripts/build_report.py`.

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

- Profiled companies: **262**, covering **370** source rows (15.7% of company rows).
- Entities profiled: 274 of 2,194 (12.5%).
- By tier: 109 large or national names, 153 small and mid-size companies (the tier that matters most for new clients).
- Every other entity is listed with a fit score in `data/entities_ranked.csv` (2,194 rows). Statuses: researched, searched with nothing found (kept in the list), or not yet searched.
- The remaining entities are mostly small local trades with little public information. `data/research_backlog.csv` ranks the next 200 by group size, type code and mailbox quality.
- Confidence of the profiles: Medium 141, Good 63, Low 58.

## 6. Fundamentals of the profiled set

Descriptive only. Public figures are third-party estimates in many cases and were not collected for every company, so each statistic states how many companies it rests on.

| Ownership | Companies | Share |
|---|---:|---:|
| Private (family or Australian) | 126 | 48.1% |
| Foreign-owned subsidiary or affiliate | 72 | 27.5% |
| Unclear or regional group | 42 | 16.0% |
| Listed company | 10 | 3.8% |
| Subsidiary of a listed Australian group | 5 | 1.9% |
| Franchise network | 4 | 1.5% |
| Government-owned | 3 | 1.1% |

- Listed on a stock exchange: 6 of 262.
- Employees known for 25 companies: median 2,000, mean 5,500, largest 34,683, smallest 600.
- Revenue (A$ million) known for 11 companies: median 978, largest 23,125, smallest 117.6.

| Sector (profiled) | Companies |
|---|---:|
| Transport & trucks | 18 |
| Services & facilities | 12 |
| Power & electrical | 7 |
| Mining & resources | 7 |
| Energy & utilities | 6 |
| Industrial & engineering | 6 |
| Industrial supply | 6 |
| Equipment hire & rental | 5 |
| Parts & distribution | 5 |
| Filtration & components | 4 |
| Franchise networks | 4 |
| Transport & logistics | 3 |
| Auto electrical and air conditioning | 2 |
| Truck dealership | 2 |
| Government & community | 2 |
| Engineering & fabrication | 2 |
| Fire protection | 2 |
| Electrical contracting | 2 |
| Truck and bus dealership | 2 |
| Vehicle leasing and fleet management | 2 |
| Exhausts and custom fabrication | 1 |
| Industrial and commercial doors | 1 |
| Crane hire and transport | 1 |
| Asphalt and bitumen paving | 1 |
| Self-propelled crop sprayers | 1 |
| Pneumatics and compressed air | 1 |
| Truck, bus and trailer brake systems supply | 1 |
| Compressed air equipment | 1 |
| Compressed air sales and rental | 1 |
| Battery importing and distribution | 1 |
| Mobile lighting towers and power equipment | 1 |
| Pest control | 1 |
| Fire protection services | 1 |
| Auto and industrial parts distribution | 1 |
| Electrical engineering, mining and industrial electrification | 1 |
| Fuel distribution | 1 |
| Insurance broking and risk advice | 1 |
| Auto electrical | 1 |
| Electricity and gas retail | 1 |
| AdBlue (diesel exhaust fluid) manufacture | 1 |
| Heavy engineering and component repair | 1 |
| Employer and industry association | 1 |
| Corrosion protection products | 1 |
| Testing, inspection and laboratory services | 1 |
| Industry association (trucking) | 1 |
| Auto electrical, lighting and safety products distribution | 1 |
| Bearings and power transmission distribution | 1 |
| Generators and welding equipment supply | 1 |
| Truck and machinery dealer | 1 |
| Commercial truck and trailer dealership; agriculture machinery | 1 |
| Building and industrial supplies / fasteners | 1 |
| Freight forwarding & 3PL | 1 |
| Truck repairs and servicing | 1 |
| Energy management and power electronics manufacturing | 1 |
| Courier and freight | 1 |
| Compressed air, blowers and power equipment | 1 |
| Diesel repair & parts | 1 |
| Fire protection and security services | 1 |
| Electrical wholesale | 1 |
| Workers compensation insurance (NSW coal industry) | 1 |
| Generator and power control systems | 1 |
| Electrical, HVAC and plumbing contractor | 1 |
| Hydraulics, pneumatics and fluid handling | 1 |
| Industrial cooling and heat exchange | 1 |
| Truck dealership and service | 1 |
| Fuel and lubricants distribution | 1 |
| Crane hire and heavy lifting | 1 |
| Forklifts and material handling | 1 |
| Belts, hoses and drive components distribution | 1 |
| Water and wastewater treatment | 1 |
| IT hardware and services | 1 |
| Turbochargers and diesel fuel injection parts | 1 |
| Storage and materials-handling systems | 1 |
| Diesel engines, parts and service | 1 |
| Automotive aftermarket driveline parts and services | 1 |
| Drivetrain, engine and transmission supply and service | 1 |
| Pump manufacturing | 1 |
| Electrical, fire and biomedical compliance testing | 1 |
| LPG supply | 1 |
| Industrial batteries and stored energy | 1 |
| Electrical, communications & energy services | 1 |
| Aftermarket diesel engine parts | 1 |
| Engine systems & filtration supply/fabrication | 1 |
| Electrical, refrigeration and solar | 1 |
| Credit bureau and data analytics | 1 |
| Security systems installation and service | 1 |
| Expense and payment management software (SaaS) | 1 |
| Crane hire & heavy lifting | 1 |
| Fuel tank cleaning and fuel additives | 1 |
| Road freight | 1 |
| Compressors, vacuum and blowers | 1 |
| Generator sets | 1 |
| Crane hire / lifting | 1 |
| Earthmoving and quarry products | 1 |
| Timber flooring and noise and vibration control | 1 |
| Cable assemblies and wiring harnesses | 1 |
| Safety, industrial and workwear supply | 1 |
| Low-voltage electrical equipment manufacturing | 1 |
| Tool kits and tool control systems | 1 |
| Heavy vehicle repairs and parts | 1 |
| Heavy equipment sales and support (mining and construction) | 1 |
| Heavy haulage & transport | 1 |
| Local government | 1 |
| Water treatment and industrial cleaning | 1 |
| Noise control products | 1 |
| Vocational training (RTO) | 1 |
| Electrical and mechanical contracting and engineering | 1 |
| Motor vehicle and truck dealership | 1 |
| Security systems integration | 1 |
| Engineering and fabrication | 1 |
| Metal fabrication and engineering | 1 |
| Trailer manufacturing and sales | 1 |
| Recruitment and workforce solutions | 1 |
| Elevators, escalators & building access | 1 |
| Professional services (audit, tax, advisory, consulting) | 1 |
| Electrical switchgear | 1 |
| Civil and building construction | 1 |
| Industrial coatings and paint manufacturing | 1 |
| Optical retail | 1 |
| Truck parts and repairs | 1 |
| Engineered exhausts and thermal covers for heavy equipment | 1 |
| Mining equipment machining and rock drill rebuilds | 1 |
| Staffing and recruitment | 1 |
| Plumbing and gas fitting | 1 |
| Alternator sales and support | 1 |
| Precision engineering and contract manufacturing | 1 |
| Mobile fuel and lubricant delivery | 1 |
| Freight and haulage | 1 |
| Apprenticeship employment & training | 1 |
| Axial fans (industrial cooling/ventilation) | 1 |
| Heavy vehicle accident repairs | 1 |
| Heavy-duty exhaust manufacture and supply | 1 |
| Exhaust and emissions products | 1 |
| Compressors and pressure systems | 1 |
| Industrial and diesel engine equipment | 1 |
| Water and sewerage utility | 1 |
| Truck dealership (Western Star) | 1 |
| Cleaning products and paint supplies | 1 |
| Energy retail and generation | 1 |
| Transport and logistics | 1 |
| Bulk fuel storage tanks and dispensing | 1 |
| Road freight and distribution | 1 |
| Diesel generators and lighting towers | 1 |
| Courier and taxi truck services | 1 |
| Engine reconditioning tools distributor | 1 |
| Commercial construction | 1 |
| Seals manufacture | 1 |
| Industrial parts washer manufacturing | 1 |
| Bearings and power transmission supplies | 1 |
| Marine and rigging hardware | 1 |
| Truck and trailer accident repair | 1 |
| Workplace and road safety retail and hire | 1 |
| Shipping container hire, sales and logistics | 1 |
| Marketing and directories | 1 |
| Facility management and commercial cleaning | 1 |
| Workplace safety signs and labels | 1 |
| Accounting and advisory | 1 |
| Heavy haulage | 1 |
| Fire protection and safety | 1 |
| Plastic and rubber product protection manufacturing | 1 |
| Truck dealership (IVECO) | 1 |
| Non-profit first aid, training and event health services | 1 |
| Office products supply | 1 |
| Transformer manufacturing | 1 |
| Pumps and rotating equipment services | 1 |
| Materials-handling equipment and heavy engineering | 1 |
| Freight and express transport | 1 |
| Freight and logistics | 1 |
| Truck and trailer repairs, servicing and parts | 1 |
| Engine reconditioning and machining | 1 |
| Apprentice and trainee employment | 1 |
| Cable manufacturing | 1 |
| Industry association | 1 |
| IT solutions and managed services | 1 |
| Equipment and container hire | 1 |
| Express delivery and logistics | 1 |
| Workplace and material handling equipment | 1 |
| Critical digital infrastructure (power and cooling) | 1 |
| Motor dealership (cars and trucks) | 1 |
| Truck dealer and workshop | 1 |
| Marine and diesel repairs | 1 |
| Caterpillar dealer | 1 |
| Instant boiling and chilled water systems | 1 |

## 7. Small and mid-size companies

These are the companies most likely to become clients of a small software team. For each, the profile lists how the business works and where software could help. The opportunity notes are inferences from public descriptions, not statements by the companies.

| Company | Size | Sector | HQ | Confidence |
|---|---|---|---|---|
| [A Grade Auto Electrics Pty Ltd](../research/a-grade-auto-electrics-pty-ltd-e0167.md) | Small | Auto electrical and air conditioning | Acacia Ridge QLD | Low |
| [AAA Exhausts & Fabrications](../research/aaa-exhausts-and-fabrications-e0116.md) | Small | Exhausts and custom fabrication | Paget (Mackay) QLD | Low |
| [ABC Heavy Engineering (Australian Bearings Corporation Pty Ltd)](../research/australian-bearings-corporation-pty-e0123.md) | Small to mid-size | Heavy engineering and component repair | Mackay, Queensland | Low |
| [ACR Complete Hire Pty Ltd (Advanced Cranes)](../research/acr-complete-hire-pty-ltd-t-a-advanc-e0158.md) | Mid | Crane hire and transport | Victoria (Ballarat, Melbourne, Geelong) | Medium |
| [AMCAP (formerly Skipper Transport Parts)](../research/amcap-skipper-transport-parts-e0220.md) | Mid | Auto and industrial parts distribution | Welshpool WA | Medium |
| [Able Door Services](../research/able-door-services-nsw-pty-ltd-e0125.md) | Small | Industrial and commercial doors | Wetherill Park NSW | Medium |
| [Adelaide Bitumen](../research/adelaide-bitumen-contractors-e0147.md) | Small | Asphalt and bitumen paving | Cavan SA | Medium |
| [Adtrans Truck Centre](../research/adtrans-truck-centre-e0156.md) | Mid-size | Truck dealership | Victoria and NSW | Medium |
| [Agrifac Australia Pty Ltd](../research/agrifac-australia-pty-ltd-e0173.md) | Small | Self-propelled crop sprayers | North Adelaide SA | Medium |
| [Air Automation Group](../research/air-automation-group-pty-ltd-e0179.md) | Small | Pneumatics and compressed air | Australia | Medium |
| [Air Brake Corporation of Australia Pty Ltd](../research/air-brake-corporation-e0180.md) | Small to mid-size | Truck, bus and trailer brake systems supply | Hornsby, NSW | Low |
| [Air Energy Pty Ltd](../research/air-energy-pty-ltd-e0181.md) | Small | Compressed air equipment | Knoxfield VIC | Low |
| [Air Powered Services Pty Ltd](../research/air-powered-services-pty-ltd-e0186.md) | Small | Compressed air sales and rental | Tullamarine VIC | Medium |
| [Air Radiators](../research/air-radiators.md) | Mid-size | Industrial & engineering | Lara VIC | Medium |
| [All Metal Solutions](../research/all-metal-solutions-pty-ltd-e0206.md) | Small | Engineering & fabrication | Mackay (Paget), QLD | Medium |
| [Allight Pty Ltd](../research/allight-pty-ltd-e0203.md) | Mid | Mobile lighting towers and power equipment | Landsdale (Perth) WA | Medium |
| [Allstate Pest Control Pty Ltd](../research/allstate-pest-control-pty-ltd-e0207.md) | Small to mid-size | Pest control | Adelaide, SA | Good |
| [Alpha Fire Protection](../research/alpha-fire-protection-pty-ltd-e0214.md) | Small | Fire protection services | Coorparoo QLD | Low |
| [Arkon Auto Electrical & Instruments Pty Ltd](../research/arkon-auto-electrical-e0255.md) | Small | Auto electrical | Wodonga VIC | Medium |
| [Australian Inhibitor Pty Ltd](../research/australian-inhibitor-pty-ltd-e0299.md) | Small | Corrosion protection products | Dandenong South VIC | Medium |
| [Australian Trucking Association](../research/australian-trucking-association-act-e2045.md) | Small to mid-size | Industry association (trucking) | Forrest, ACT | Good |
| [Auto Electrical Imports Pty Ltd (AEI)](../research/auto-electrical-imports-e0164.md) | Small to mid-size | Auto electrical, lighting and safety products distribution | Queensland (started in Cleveland, QLD) | Medium |
| [BAC Systems](../research/bac-systems.md) | Small to mid-size | Industrial & engineering | Glendenning NSW | Medium |
| [Bell & Orders Pty Ltd](../research/bell-orders-pty-ltd-e0335.md) | Small | Generators and welding equipment supply | Heidelberg West, Victoria | Low |
| [Bicknells Transport](../research/bicknells-transport.md) | Small | Transport & trucks | Goulburn Valley VIC | Low |
| [Bishops Transport](../research/g-bishops-transport-services-e0033.md) | Small to mid-size | Road freight | Forrestfield, WA | Medium |
| [Black Truck Sales](../research/black-truck-sales-qld-e0353.md) | Mid-size | Truck and machinery dealer | Toowoomba QLD | Medium |
| [Building & Industrial Supplies Group Pty Limited](../research/building-industrial-supplies-group-e0359.md) | Small to mid-size | Building and industrial supplies / fasteners | Australia (state not confirmed) | Low |
| [CBC Australia (Consolidated Bearing Co)](../research/cbc-australia-consolidated-bearing-co.md) | Mid-size | Industrial supply | Australia-wide | Medium |
| [CMV Truck & Bus](../research/cmv-truck-bus.md) | Mid-size | Transport & trucks | Victoria (Derrimut and seven other sites) | Medium |
| [COR Cooling](../research/cor-engineered-cooling-pty-ltd-e0498.md) | Small to mid-size | Industrial cooling and heat exchange | Rutherford, NSW (Hunter region) | Medium |
| [Canberra Truck Repairs Pty Limited (CTR)](../research/canberra-truck-repairs-pty-ltd-e0407.md) | Small to mid-size | Truck repairs and servicing | Canberra region (listing shows Queanbeyan NSW) | Low |
| [Caps Australia Pty Ltd](../research/caps-australia-pty-ltd-e0414.md) | Small to mid-size | Compressed air, blowers and power equipment | Welshpool, WA | Low |
| [Captech Pty Ltd (Ampcontrol Captech)](../research/capacitor-technologies-pty-ltd-e0415.md) | Small to mid-size | Energy management and power electronics manufacturing | Ferntree Gully, Vic | Low |
| [Central West Diesel](../research/central-west-diesel-pty-ltd-e0438.md) | Small | Diesel repair & parts | Forbes, NSW | Low |
| [Coal Mines Insurance Pty Ltd (CMI), subsidiary of Coal Services Pty Limited](../research/coal-mines-insurance-pty-ltd-e0469.md) | Mid-size | Workers compensation insurance (NSW coal industry) | New South Wales | Good |
| [ComAp Pty Ltd](../research/comap-pty-ltd-e0476.md) | Small to mid-size | Generator and power control systems | Adelaide SA per one source (other sources say Perth WA or Yarraville VIC) | Medium |
| [Comlek Group Pty Ltd](../research/comlek-group-pty-ltd-e0044.md) | Mid | Electrical, HVAC and plumbing contractor | Mackay Harbour QLD | Medium |
| [Cooper Fluid Systems](../research/cooper-fluid-systems-e0447.md) | Mid | Hydraulics, pneumatics and fluid handling | Branches in QLD, NSW, VIC, WA and TAS | Medium |
| [Crib Point Engineering Pty Ltd](../research/crib-point-engineering-pty-ltd-e0508.md) | Small | Engineering & fabrication | Crib Point, Victoria | Low |
| [Crokers Fuel & Oils Pty Ltd](../research/crokers-fuel-oils-pty-ltd-e0518.md) | Small to mid-size | Fuel and lubricants distribution | Paget (Mackay), QLD | Medium |
| [Crokers Truck Centre](../research/croker-truck-centre-e0519.md) | Small to mid-size | Truck dealership and service | Mackay, QLD | Medium |
| [Crossy's Crane Hire](../research/crossy-s-crane-hire-e0521.md) | Small | Crane hire and heavy lifting | Cairns, Queensland | Low |
| [DGL AUSblue Pty Ltd](../research/ausblue-pty-ltd-e0049.md) | Mid | AdBlue (diesel exhaust fluid) manufacture | Brisbane QLD (earlier reports: WA) | Medium |
| [De.mem Limited (with Stevco Seals & Pumps Victoria)](../research/de-mem-stevco-pty-ltd-e0048.md) | Mid | Water and wastewater treatment | Perth WA; manufacturing at Caboolture QLD | Medium |
| [Denco Diesel & Turbo](../research/denco-diesel-turbo-e1290.md) | Small to mid-size | Turbochargers and diesel fuel injection parts | Australia (head office not stated in results) | Medium |
| [Dexion (Australia) Pty Ltd](../research/dexion-australia-pty-ltd-e0575.md) | Mid-size | Storage and materials-handling systems | Seven Hills, NSW | Medium |
| [Diesel Parts & Service Pty Ltd](../research/diesel-parts-service-pty-ltd-e0584.md) | Small to mid-size | Diesel engines, parts and service | Hamilton, Brisbane QLD | Medium |
| [Driveline Services Australia Pty Ltd](../research/driveline-services-australia-e0602.md) | Mid-size | Automotive aftermarket driveline parts and services | Acacia Ridge, Queensland | Medium |
| [Ebsray Pumps Pty Limited](../research/ebs-ray-pumps-pty-ltd-e1721.md) | Mid-size | Pump manufacturing | Cromer, Sydney NSW | Good |
| [Electrical Testing Services Pty Ltd (ETS)](../research/electrical-testing-services-pt-l-aud-e0053.md) | Small to mid-size | Electrical, fire and biomedical compliance testing | NSW (Castle Hill / Baulkham Hills) | Medium |
| [Engine Australia](../research/engine-australia-e0662.md) | Small to mid-size | Aftermarket diesel engine parts | Australia (location not stated in results) | Low |
| [Engine Protection Equipment Pty Ltd (EPE)](../research/engine-protection-equipment-pty-ltd-e0674.md) | Small to mid-size | Engine systems & filtration supply/fabrication | Bibra Lake WA | Good |
| [Enirgi Power Storage Pty Ltd (formerly Alco Battery Sales (Aust) Pty Limited)](../research/alco-battery-sales-aust-pty-ltd-e0666.md) | Mid-size | Battery importing and distribution | NSW (began in Sydney); branches listed in Orange NSW and Toowoomba QLD | Medium |
| [Enwise Electrical Pty Ltd](../research/enwise-electrical-pty-ltd-e0671.md) | Small to mid-size | Electrical, refrigeration and solar | Emerald, Queensland | Medium |
| [Fleurieu Security Systems](../research/fleurieu-security-systems-e0731.md) | Small | Security systems installation and service | Victor Harbor, SA | Low |
| [Followmont Transport](../research/followmont-transport.md) | Large | Transport & trucks | Brisbane QLD | Good |
| [Fraedom Pty Ltd (formerly Spendvision, earlier Circum Solutions)](../research/fraedom-pty-ltd-e1899.md) | Mid-size | Expense and payment management software (SaaS) | Australian entity; group headquarters listed as London, UK | Medium |
| [Freo Group Pty Ltd (formerly Freo Machinery)](../research/freo-machinery-e0752.md) | Mid-size | Crane hire & heavy lifting | Western Australia (Bibra Lake / Collie listings) | Medium |
| [Fuel Doctors Australia Pty Ltd](../research/fuel-doctors-australia-pty-ltd-e0758.md) | Small | Fuel tank cleaning and fuel additives | Oxley (Brisbane) QLD | Low |
| [G.P. Embelton & Company Pty Ltd](../research/gp-embelton-and-co-pty-ltd-qld-e0642.md) | Mid | Timber flooring and noise and vibration control | Coburg North VIC | Low |
| [Genelite Pty Ltd](../research/genelite-pty-ltd-e0055.md) | Mid | Generator sets | Salisbury (Brisbane) QLD | Medium |
| [Geraldton Cranes](../research/geraldton-cranes-pty-ltd-e0056.md) | Small | Crane hire / lifting | Geraldton, WA | Low |
| [Golding Contractors](../research/golding-contractors.md) | Mid to large | Mining & resources | Queensland | Medium |
| [Goodsell Earthmoving Pty Ltd](../research/goodsell-earthmoving-pty-ltd-e0802.md) | Small to mid-size | Earthmoving and quarry products | Townsville, Queensland | Low |
| [Hallam Truck Centre](../research/hallam-truck-centre.md) | Mid-size | Transport & trucks | Hallam VIC | Medium |
| [Harnex](../research/harnex-pty-ltd-e0835.md) | Small | Cable assemblies and wiring harnesses | Brendale, QLD | Low |
| [Hartwigs Trucks Pty Ltd](../research/hartwig-s-trucks-pty-ltd-e0837.md) | Mid-size | Truck and bus dealership | Wagga Wagga NSW | Good |
| [Heatleys (Heatley Sales Pty Ltd)](../research/heatley-sales-pty-ltd-e0846.md) | Mid-size | Safety, industrial and workwear supply | Canning Vale, Western Australia | Medium |
| [Heinemann Electric Pty Ltd t/as CBI-electric: Australia](../research/heinemann-electrical-pty-ltd-e0426.md) | Mid-size | Low-voltage electrical equipment manufacturing | Hallam, Melbourne VIC | Medium |
| [Henchman Products Pty Ltd](../research/henchman-products-pty-ltd-e0059.md) | Mid | Tool kits and tool control systems | Cardiff (Newcastle) NSW | Medium |
| [Hi-Torque](../research/hi-torque-truck-spares-e0855.md) | Small | Heavy vehicle repairs and parts | Wetherill Park NSW (also Dubbo NSW) | Low |
| [Hogan's Heavy Haulage](../research/hogans-heavy-haulage-pty-ltd-e0061.md) | Small to mid-size | Heavy haulage & transport | Hunter Valley, NSW | Low |
| [HoseCo Australia](../research/hoseco-australia.md) | Small to mid-size | Parts & distribution | Midvale WA | Low to medium |
| [Hydro-Chem Pty Ltd (Australian HydroChem)](../research/hydrochem-pty-ltd-e0063.md) | Small | Water treatment and industrial cleaning | Braeside VIC | Low |
| [Hydrosteer](../research/hydrosteer.md) | Small to mid-size | Parts & distribution | Bayswater and Laverton North VIC | Medium |
| [IAC Acoustics (Australia) Pty Ltd](../research/iac-acoustics-australia-pty-ltd-e0888.md) | Small | Noise control products | Sydney NSW | Medium |
| [Industrial Plant Training Group Pty Ltd, trading as Start Training Group](../research/industrial-plant-training-group-e0096.md) | Small to mid-size | Vocational training (RTO) | Ferntree Gully, Victoria | Medium |
| [Inland Truck Centres](../research/inland-truck-centres.md) | Mid-size | Transport & trucks | Dubbo NSW (head office) | Low to medium |
| [J&P Richardson Industries (JPR)](../research/j-p-richardson-industries-pty-ltd-e0963.md) | Mid-size | Electrical and mechanical contracting and engineering | Wacol, QLD | Medium |
| [J.T. Fossey (Sales) Pty Ltd](../research/j-t-fossey-sales-pty-ltd-e0968.md) | Mid-size | Motor vehicle and truck dealership | Tamworth NSW (inferred) | Medium |
| [JD Security](../research/jd-security-pty-ltd-e0943.md) | Mid-size | Security systems integration | Brisbane QLD (one source says Wetherill Park NSW) | Medium |
| [JJ's Waste & Recycling](../research/jj-s-waste-recycling.md) | Mid-size | Services & facilities | Brisbane QLD and Victoria | Medium |
| [Jenkin Bros Engineers (Australia) Pty Ltd](../research/jenkin-bros-engineers-aust-p-l-ce-e0945.md) | Mid-size | Engineering and fabrication | Melbourne outer east, VIC | Medium |
| [Jenkin Bros Engineers (Australia) Pty Ltd, trading as Jenera](../research/jenkin-bros-engineers-aust-p-l-e0944.md) | Small to mid-size | Metal fabrication and engineering | Bayswater, Victoria (Melbourne) | Good |
| [John Papas Trailers](../research/john-papas-trailers-aust-pty-ltd-e1654.md) | Small to mid-size | Trailer manufacturing and sales | Welshpool, WA | Medium |
| [KSG Civil and Construction Pty Ltd](../research/ksg-civil-and-construction-pty-ltd-e0066.md) | Small | Civil and building construction | Mackay QLD | Low |
| [Kraus & Naimer Pty Ltd](../research/kraus-naimer-pty-ltd-e1013.md) | Mid | Electrical switchgear | Ashfield NSW | Medium |
| [Lacnam Paints Australia](../research/lacnam-paints-australia-e1021.md) | Small | Industrial coatings and paint manufacturing | Girraween NSW | Low |
| [Laser Electrical Swan Hill (formerly Elliott's Electrical)](../research/elliott-s-electrical-e1026.md) | Small to mid-size | Electrical contracting | Swan Hill, Vic | Medium |
| [MRAEL Limited](../research/mrael-limited-e1162.md) | Mid-size | Apprenticeship employment & training | Mackay, QLD | Medium |
| [MTQ Engine Systems](../research/mtq-engine-systems.md) | Mid-size | Parts & distribution | Australia-wide (head office Victoria) | Medium |
| [Mackay Truck Parts & Repairs](../research/mackay-truck-parts-service-e1064.md) | Small | Truck parts and repairs | Paget (Mackay) QLD | Medium |
| [Mammoth Equipment & Exhausts (MEI Group)](../research/mammoth-equipment-exhausts-e0068.md) | Mid-size | Engineered exhausts and thermal covers for heavy equipment | Canning Vale, Perth, WA | Medium |
| [Mangelsdorf Engineering Pty Ltd](../research/mangelsdorf-engineering-pty-ltd-e1085.md) | Small | Mining equipment machining and rock drill rebuilds | Perth and Kalgoorlie WA | Low |
| [McCarthy Plumbing Group (formerly David McCarthy Plumbing)](../research/mccarthy-plumbing-group-e0070.md) | Small | Plumbing and gas fitting | Laverton North, Victoria | Medium |
| [Mecc Alte Alternators Pty Ltd](../research/mecc-alte-alternators-pty-ltd-e1114.md) | Small to mid-size | Alternator sales and support | Dry Creek, SA | Medium |
| [Membrey's Transport & Crane Hire](../research/membrey-s-transport-crane-hire.md) | Small to mid-size | Equipment hire & rental | Dandenong South VIC | Medium |
| [Mildura Truck Centre](../research/mildura-truck-centre.md) | Small to mid-size | Transport & trucks | Mildura VIC | Low to medium |
| [Milspec Manufacturing Pty Ltd](../research/milspec-manufacturing-pty-ltd-e1142.md) | Small to mid-size | Precision engineering and contract manufacturing | Albury, NSW | Good |
| [Mini-Tankers Australia Pty Ltd (Refuelling Solutions group)](../research/mini-tankers-australia-pty-ltd-e1763.md) | Mid-size | Mobile fuel and lubricant delivery | Australia-wide | Medium |
| [Monaro Freight](../research/monaro-freight-e1887.md) | Small | Freight and haulage | Cooma NSW | Low |
| [Multi-wing Australia](../research/multi-wing-australia-e1173.md) | Small | Axial fans (industrial cooling/ventilation) | Tullamarine VIC | Low |
| [NQ Cleaning & Paints](../research/nq-cleaning-paints-e1610.md) | Small | Cleaning products and paint supplies | Mackay QLD | Low |
| [National Truck Repairs Newcastle Pty Ltd](../research/national-truck-repairs-newcastle-p-l-e1615.md) | Small | Heavy vehicle accident repairs | Beresfield (Newcastle), NSW | Low |
| [Nelson Exhaust (QLD) Pty Ltd](../research/nelson-exhaust-qld-pty-ltd-e1582.md) | Small | Heavy-duty exhaust manufacture and supply | Rocklea, QLD | Medium |
| [Nelson Global Products (Australian entity not confirmed)](../research/nelson-global-products-australia-pty-e0076.md) | Mid | Exhaust and emissions products | Not confirmed | Low |
| [Nessco Pressure Systems (NPS)](../research/nessco-pressure-systems-e0077.md) | Small | Compressors and pressure systems | Western Australia | Low |
| [Network Transport Services](../research/network-transport-services.md) | Small to mid-size | Transport & trucks | Clayton VIC | Low |
| [Norman G Clark (A/Asia) Pty Ltd](../research/norman-g-clark-pty-ltd-e1593.md) | Small | Industrial and diesel engine equipment | Heidelberg West VIC | Medium |
| [North East Region Water Corporation (North East Water)](../research/north-east-region-water-authority-e1588.md) | Mid | Water and sewerage utility | Wodonga VIC | Good |
| [North Star Motors](../research/north-star-motors-nsw-pty-ltd-e1605.md) | Small to mid-size | Truck dealership (Western Star) | Heatherbrae (Newcastle area) NSW | Medium |
| [O'Brien Electrical Campbellfield](../research/o-brien-electrical-campbellfield-e0052.md) | Small | Electrical contracting | Campbellfield VIC | Medium |
| [PETRO Industrial Pty Ltd](../research/petro-industrial-bne-pty-ltd-e0082.md) | Mid | Bulk fuel storage tanks and dispensing | Narangba QLD | Medium |
| [PR Power Pty Ltd](../research/pr-power-e0086.md) | Mid | Diesel generators and lighting towers | Yatala QLD | Low |
| [Parry Logistics Pty Ltd](../research/parry-logistics-e1657.md) | Small to mid-size | Transport and logistics | Taminda, NSW | Medium |
| [Pickering Transport Group (PTG)](../research/pickering-transport-pty-ltd-e1724.md) | Mid-size | Road freight and distribution | Victoria/NSW border region (Swan Hill, Murray Downs) | Medium |
| [Progress Couriers and Taxi Trucks](../research/progress-couriers-taxi-trucks-e1718.md) | Small | Courier and taxi truck services | Adelaide, SA | Low |
| [Redlands Reconditioning Supplies](../research/redlands-reconditioning-supplies-p-l-e1760.md) | Small to mid-size | Engine reconditioning tools distributor | Australia (location not stated in results) | Medium |
| [Regal Transport (formerly N&L Transport)](../research/regal-transport-group-limited-t-as-n-e1765.md) | Mid-size | Transport & logistics | Western Australia (Hazelmere) | Low |
| [Renhel Manufacturing Co Pty Ltd (Renseal)](../research/renhel-mfg-co-pty-ltd-e0454.md) | Small | Seals manufacture | Dandenong VIC | Low |
| [Robowash Pty Ltd](../research/robowash-pty-ltd-e1802.md) | Small to mid-size | Industrial parts washer manufacturing | Henderson WA | Medium |
| [Rolling Bearings Company (Tasmania) Pty Ltd](../research/rolling-bearings-company-tas-p-l-e1751.md) | Small | Bearings and power transmission supplies | Devonport, Tas | Low |
| [Ronstan International Pty Ltd](../research/ronstan-international-pty-ltd-e1806.md) | Mid | Marine and rigging hardware | Mordialloc (Melbourne) VIC | Medium |
| [Ross Transport (R & A Ross)](../research/ross-transport-r-a-ross.md) | Mid-size | Transport & trucks | Port Kembla NSW | Medium |
| [Royan Truck & Trailer Repairs Pty Ltd (Royans)](../research/royan-truck-trailer-repairs-e0090.md) | Mid-size | Truck and trailer accident repair | Australia-wide (NSW, VIC, QLD sites) | Medium |
| [SCF (SCF Containers) / S.C.F Group Pty Ltd](../research/scf-group-e1838.md) | Mid-size | Shipping container hire, sales and logistics | Adelaide SA head office, national depots | Medium |
| [Seeley Auto Electrical Pty Ltd](../research/seeley-auto-electrical-pty-ltd-e0093.md) | Small | Auto electrical and air conditioning | Kalgoorlie WA | Low |
| [Seton Australia (Brady Corporation group)](../research/seton-australia-pty-ltd-e0013.md) | Mid-size | Workplace safety signs and labels | Greystanes NSW | Medium |
| [Shaw's Darwin Transport Pty Limited](../research/shaw-s-darwin-transport-pty-e1859.md) | Mid-size | Transport & logistics | Western Sydney NSW (depot also East Arm, Darwin NT) | Medium |
| [ShineWing Australia Pty Ltd (trades as SW Accountants & Advisors)](../research/shinewing-australia-e1865.md) | Mid | Accounting and advisory | Melbourne VIC | Medium |
| [Shorelands Pty Ltd (trades as Shorelands Heavy Haulage)](../research/shorelands-pty-ltd-e1866.md) | Small | Heavy haulage | Northern Territory | Low |
| [Sicada Fire & Safety](../research/sicada-fire-safety-pty-ltd-t-a-fir-e0095.md) | Mid | Fire protection and safety | Beresfield NSW | Medium |
| [Sinclair & Rush Pty Limited](../research/sinclair-rush-pty-limited-e1875.md) | Small to mid-size | Plastic and rubber product protection manufacturing | Riverstone, NSW | Low |
| [Skipper Trucks](../research/skipper-trucks-e1882.md) | Mid-size | Truck dealership (IVECO) | Welshpool, WA | Medium |
| [South Central Trucks](../research/south-central-trucks-pty-ltd-e2102.md) | Mid-size | Truck and bus dealership | Wayville, SA | Low |
| [Stemar Electrical Products Pty Ltd](../research/stemar-electrical-products-e1915.md) | Small to mid-size | Transformer manufacturing | Revesby NSW | Medium |
| [T W Woods](../research/t-w-woods-construction-pty-ltd-e2062.md) | Small | Materials-handling equipment and heavy engineering | Tomago NSW | Low |
| [TORGAS](../research/torgas-inc-e2014.md) | Mid | Apprentice and trainee employment | Townsville QLD | Medium |
| [Tamex Transport](../research/tamex-transport-pty-ltd-e1958.md) | Small to mid-size | Freight and express transport | Tamworth NSW | Medium |
| [Tasmanian Freight Services Pty Ltd (Tasfreight)](../research/tasmanian-freight-service-e1964.md) | Mid-size | Freight and logistics | Devonport, TAS | Medium |
| [Tatiara Truck & Trailers](../research/tatiara-truck-trailers-pty-ltd-e2056.md) | Small to mid-size | Truck and trailer repairs, servicing and parts | Bordertown, South Australia | Good |
| [Teterin Engineering](../research/teterin-engineering-co-pty-limited-e0100.md) | Small to mid-size | Engine reconditioning and machining | Islington, NSW | Medium |
| [TriCab (Australia) Pty Ltd, formerly Triangle Cables (Aust) Pty Ltd](../research/triangle-cables-aust-pty-ltd-e2035.md) | Mid-size | Cable manufacturing | Port Melbourne, VIC | Good |
| [Truck Industry Council (TIC)](../research/truck-industry-council-e2044.md) | Small | Industry association | Mermaid Waters QLD | Good |
| [Truis Pty Ltd](../research/truis-pty-ltd-e2053.md) | Mid | IT solutions and managed services | Seventeen Mile Rocks (Brisbane) QLD | Medium |
| [Verdex Equipment Pty Ltd](../research/verdex-equipment-pty-ltd-e0102.md) | Mid | Workplace and material handling equipment | North Parramatta NSW (postal) | Good |
| [Wagga Motors Pty Limited](../research/wagga-motors-pty-ltd-e2110.md) | Mid-size | Motor dealership (cars and trucks) | Wagga Wagga, NSW | Medium |
| [Westco Trucks / Westco Truck Kobelco](../research/westco-truck-sales-qld-e2145.md) | Small to mid-size | Truck dealership | Rockhampton / central Queensland | Low |
| [Western Environmental](../research/western-environmental.md) | Small to mid-size | Services & facilities | Victoria | Low |
| [Whitehorse Truck Centre](../research/whitehorse-truck-centre-e2157.md) | Small | Truck dealer and workshop | Dandenong South VIC | Medium |
| [Whitsunday Diesel & Marine](../research/whitsunday-diesel-marine-e0069.md) | Small | Marine and diesel repairs | Airlie Beach QLD | Low |
| [Zip Heaters (Aust) Pty Ltd (Zip Water)](../research/zip-heaters-aust-pty-ltd-e2193.md) | Mid | Instant boiling and chilled water systems | Condell Park NSW | Good |

Recurring themes in the opportunity notes (count of mentions):

| Theme | Mentions |
|---|---:|
| Tracking (parts, jobs, deliveries) | 84 |
| Scheduling and job status | 45 |
| Quoting and ordering | 17 |
| Compliance and maintenance records | 16 |
| Duplicate or merged vendor records | 4 |
| Remittance contact per group | 2 |
- Contact kinds come from rules on the email text. No address was tested or contacted.
- Record classes come from ID prefixes. `OF` as one-off is an inference.
- Fundamentals combine company pages, IBISWorld and similar profiles. Figures from different years should not be added together without care.
- This is business analysis for payment and master-data work. It is not investment advice.
