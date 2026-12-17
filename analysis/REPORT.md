# Supplier master: fundamental analysis and statistics

Generated from `analysis/stats.json`, `data/entities.csv` and 618 files in `research/`. Rebuild with `python scripts/build_report.py`.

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

- Profiled companies: **618**, covering **730** source rows (30.9% of company rows).
- Entities profiled: 630 of 2,194 (28.7%).
- By tier: 163 large or national names, 455 small and mid-size companies (the tier that matters most for new clients).
- Every other entity is listed with a fit score in `data/entities_ranked.csv` (2,194 rows). Statuses: researched, searched with nothing found (kept in the list), or not yet searched.
- The remaining entities are mostly small local trades with little public information. `data/research_backlog.csv` ranks the next 200 by group size, type code and mailbox quality.
- Confidence of the profiles: Medium 266, Low 254, Good 98.

## 6. Fundamentals of the profiled set

Descriptive only. Public figures are third-party estimates in many cases and were not collected for every company, so each statistic states how many companies it rests on.

| Ownership | Companies | Share |
|---|---:|---:|
| Private (family or Australian) | 331 | 53.6% |
| Unclear or regional group | 175 | 28.3% |
| Foreign-owned subsidiary or affiliate | 84 | 13.6% |
| Listed company | 12 | 1.9% |
| Government-owned | 7 | 1.1% |
| Subsidiary of a listed Australian group | 5 | 0.8% |
| Franchise network | 4 | 0.6% |

- Listed on a stock exchange: 6 of 618.
- Employees known for 25 companies: median 2,000, mean 5,500, largest 34,683, smallest 600.
- Revenue (A$ million) known for 11 companies: median 978, largest 23,125, smallest 117.6.

| Sector (profiled) | Companies |
|---|---:|
| Transport & trucks | 18 |
| Services & facilities | 12 |
| Truck dealership | 8 |
| Electrical contracting | 8 |
| Power & electrical | 7 |
| Mining & resources | 7 |
| Energy & utilities | 6 |
| Industrial & engineering | 6 |
| Industrial supply | 6 |
| Auto electrical and air conditioning | 5 |
| Equipment hire & rental | 5 |
| Parts & distribution | 5 |
| Commercial cleaning | 4 |
| Filtration & components | 4 |
| Crane hire | 4 |
| Franchise networks | 4 |
| Electricity and gas retail | 3 |
| Transport & logistics | 3 |
| Livestock transport | 3 |
| Government & community | 2 |
| Metal fabrication and machining | 2 |
| Lifting, rigging and height safety | 2 |
| Engineering & fabrication | 2 |
| Fire protection services | 2 |
| Fire protection | 2 |
| Plumbing | 2 |
| Local government | 2 |
| Electrical wholesale | 2 |
| Office products supply | 2 |
| Freight and logistics | 2 |
| Road freight | 2 |
| Engineering and fabrication | 2 |
| Engine reconditioning and machining | 2 |
| Electricity distribution network | 2 |
| Crane hire and heavy haulage | 2 |
| Truck and bus dealership | 2 |
| Metal fabrication and engineering | 2 |
| Metal fabrication | 2 |
| Vehicle leasing and fleet management | 2 |
| Plumbing and gas fitting | 2 |
| Lubrication and fluid-handling equipment | 1 |
| Lifting and rigging equipment, testing and inspection | 1 |
| Shopfitting and cabinetmaking | 1 |
| Exhausts and custom fabrication | 1 |
| Workbench and workstation manufacturing | 1 |
| Industrial and commercial doors | 1 |
| Weighing equipment sales, hire, calibration and repair | 1 |
| In-field vehicle testing, including ADAS and autonomous vehicle testing | 1 |
| Heavy equipment engineering, cooling and line boring | 1 |
| Spill response and environmental compliance | 1 |
| Electrical, air conditioning and energy services (inferred from trading names) | 1 |
| Spill control and workplace safety supplies | 1 |
| Fire protection, electronic security, data and nurse-call systems | 1 |
| Courier and freight forwarding | 1 |
| Crane hire and transport | 1 |
| Real estate agency | 1 |
| Industrial workstations, storage cabinets and furniture | 1 |
| Generator and switchgear enclosures and power solutions | 1 |
| Asphalt and bitumen paving | 1 |
| Payroll and HR services | 1 |
| Security installation and monitoring | 1 |
| Materials handling equipment | 1 |
| Industrial computing and IoT hardware | 1 |
| Automotive electrical and 4WD accessories | 1 |
| Agricultural machinery and steel manufacturing | 1 |
| Self-propelled crop sprayers | 1 |
| Pneumatics and compressed air | 1 |
| Truck, bus and trailer brake systems supply | 1 |
| Compressed air equipment | 1 |
| Industrial and medical gases | 1 |
| Compressed air sales and rental | 1 |
| Painting contractor (residential, commercial, heritage, government) | 1 |
| Overnight express road freight | 1 |
| Custom metal machinery manufacturing | 1 |
| Signage and brand fit-outs | 1 |
| Battery importing and distribution | 1 |
| Exhaust and noise-control manufacturing | 1 |
| Garage doors, roller shutters and gates | 1 |
| Mobile lighting towers and power equipment | 1 |
| Pest control | 1 |
| Online business and software (unclear) | 1 |
| Automotive aftercare and accessories | 1 |
| Personal protective equipment and workplace safety | 1 |
| Auto and industrial parts distribution | 1 |
| Occupational health and hygiene consulting | 1 |
| Aviation and defence events | 1 |
| Wiring harness and electrical assembly manufacturing | 1 |
| Commercial debt recovery | 1 |
| Electrical engineering, mining and industrial electrification | 1 |
| Fuel distribution | 1 |
| IT hardware, software and services | 1 |
| Height safety systems and inspections | 1 |
| Insurance broking and risk advice | 1 |
| Industrial engineering and fabrication | 1 |
| Non-destructive testing and asset integrity inspection | 1 |
| Storage systems manufacturing (office and warehouse) | 1 |
| Industrial equipment manufacturing and fabrication | 1 |
| Electrical and industrial automation distribution | 1 |
| Water treatment design and chemicals | 1 |
| Water utility (potable supply) | 1 |
| Electrical engineering, automation and contracting | 1 |
| Document scanning, storage and records management | 1 |
| Auto electrical | 1 |
| Rapid prototyping and engineering prototypes | 1 |
| Cleaning equipment sales and rental | 1 |
| Contract assembly and manufacturing outsourcing | 1 |
| Plant inspection and certification | 1 |
| Metalworking and workshop machinery | 1 |
| Security systems | 1 |
| Environmental monitoring and consulting | 1 |
| Vocational training (automotive) | 1 |
| Machine tools and engineering supplies | 1 |
| Tool and die making and CNC machining | 1 |
| Accounting and payroll software | 1 |
| AdBlue (diesel exhaust fluid) manufacture | 1 |
| Fire protection design, installation and servicing | 1 |
| Health services and training | 1 |
| Label manufacturing | 1 |
| Recruitment, labour hire and outplacement | 1 |
| Access equipment hire | 1 |
| Elevated work platform and access equipment hire | 1 |
| Heavy engineering and component repair | 1 |
| Regional newspapers and news sites | 1 |
| Industry peak body (hydrogen) | 1 |
| Employer and industry association | 1 |
| Corrosion protection products | 1 |
| Testing, inspection and laboratory services | 1 |
| Not-for-profit membership body (disability inclusion) | 1 |
| Vocational training for resources and industrial sectors | 1 |
| Rail electro-technology and systems integration | 1 |
| Industrial and commercial floor sweepers and scrubbers | 1 |
| Industry association (trucking) | 1 |
| Auto electrical, lighting and safety products distribution | 1 |
| Payroll and HR software and services | 1 |
| Gate, door and access control automation | 1 |
| Distribution of safety cutting tools (inferred from the Martor link) | 1 |
| Materials handling, safety and storage equipment | 1 |
| Industrial water treatment equipment | 1 |
| Truck and auto parts | 1 |
| Workplace and pedestrian safety products | 1 |
| Custom trailers and camper trailers | 1 |
| Battery sales and solar installation | 1 |
| Battery supply and custom battery packs | 1 |
| Washroom hygiene supplies | 1 |
| Bus and coach manufacturing and sales | 1 |
| Accounting, tax and advisory | 1 |
| Switchboard design and manufacture | 1 |
| Bearings and power transmission distribution | 1 |
| Courier | 1 |
| Generators and welding equipment supply | 1 |
| Hydraulics, pneumatics and fuel equipment services | 1 |
| Thermal coal mining | 1 |
| Engineering support and steel fabrication | 1 |
| Large industrial and residential ceiling fans | 1 |
| Process control and tank level instruments | 1 |
| Not confirmed | 1 |
| Custom metal fabrication | 1 |
| Modular buildings and workforce accommodation | 1 |
| Truck and machinery dealer | 1 |
| Heavy vehicle service | 1 |
| Freight and refrigerated transport | 1 |
| Truck, vehicle sales and paint and panel | 1 |
| Air conditioning and commercial refrigeration | 1 |
| Payments and financial software | 1 |
| Electric motor supply and repair | 1 |
| Heavy vehicle towing and repair | 1 |
| Residential and commercial painting | 1 |
| Freight logistics and storage | 1 |
| Diesel and hydraulic workshop | 1 |
| Commercial truck and trailer dealership; agriculture machinery | 1 |
| Standards, certification and training | 1 |
| Building, fasteners and industrial supplies | 1 |
| Building and industrial supplies / fasteners | 1 |
| Industrial and building supplies | 1 |
| Bulk fuel supply and fuel cards | 1 |
| Distribution of consumables and packaging | 1 |
| Truck sales and service | 1 |
| Surface preparation and air blast equipment | 1 |
| Industry association for bus operators | 1 |
| Mechanical repair and hydraulics installation | 1 |
| Air conditioning, plumbing and electrical services | 1 |
| Steel fabrication and engineering | 1 |
| Freight forwarding & 3PL | 1 |
| Concreting | 1 |
| Mine maintenance services | 1 |
| Electrical and communications cabling | 1 |
| Marine transmissions, diesel engines and generator hire | 1 |
| Electrical cable supply | 1 |
| Janitorial and facility supplies | 1 |
| Truck repairs and servicing | 1 |
| Energy management and power electronics manufacturing | 1 |
| Truck and tractor dealer group | 1 |
| Overhead cranes and hoists | 1 |
| Courier and freight | 1 |
| Compressed air, blowers and power equipment | 1 |
| Heavy transport and freight | 1 |
| Wholesale batteries | 1 |
| Chemical manufacturing | 1 |
| Hydraulics, engineering and scaffold services for mining | 1 |
| Crane hire (per one profile) | 1 |
| Commercial real estate services | 1 |
| Construction and industrial trade supplies | 1 |
| Precision machining and fabrication | 1 |
| Tool supplier | 1 |
| Diesel repair & parts | 1 |
| Lifting, rigging and inspection services | 1 |
| Disability, foster care and allied health services | 1 |
| Spray, powder coating and fluid handling equipment | 1 |
| Surface treatment chemicals and aerospace products | 1 |
| Pallet and container pooling | 1 |
| Fabrication and engineering | 1 |
| Fire protection and security services | 1 |
| Resource recovery and recycling | 1 |
| Retail water and sewerage utility | 1 |
| Septic systems, tanks and pumps | 1 |
| Workforce accommodation and catering | 1 |
| Electric motor repair and rewinding | 1 |
| Towing and heavy vehicle recovery | 1 |
| Oil analysis, filtration and lubrication | 1 |
| Pallets and crates, plus pine sawmill and treated timber | 1 |
| Workers compensation insurance (NSW coal industry) | 1 |
| Agricultural machinery dealer | 1 |
| Temperature-controlled transport and storage | 1 |
| Generator and power control systems | 1 |
| Electrical, HVAC and plumbing contractor | 1 |
| Telecommunications, SIP trunking and radio networks | 1 |
| Toll road operation | 1 |
| Industrial storage and spill containment equipment | 1 |
| Material handling and warehouse automation | 1 |
| Temporary cooling and heating hire | 1 |
| Hydraulics, pneumatics and fluid handling | 1 |
| Industrial cooling and heat exchange | 1 |
| Flags and banners | 1 |
| Residential and commercial building | 1 |
| Fastener and trade distribution | 1 |
| Cooling equipment maintenance and supply | 1 |
| Freight forwarding and contract logistics | 1 |
| Commercial credit reporting | 1 |
| Diesel and generator repairs | 1 |
| Truck dealership and service | 1 |
| Fuel and lubricants distribution | 1 |
| Generators and compressed air equipment | 1 |
| Crane hire and heavy lifting | 1 |
| Forklifts and material handling | 1 |
| Critical communications and telecommunications systems | 1 |
| Livestock haulage | 1 |
| Engine machining and reconditioning | 1 |
| Contracting and building services | 1 |
| Pre-employment screening | 1 |
| Cleaning and facility services | 1 |
| Hotshot freight and heavy haulage | 1 |
| Plumbing and roofing | 1 |
| Earthmoving and civil contracting | 1 |
| Belts, hoses and drive components distribution | 1 |
| Water and wastewater treatment | 1 |
| IT hardware and services | 1 |
| Turbochargers and diesel fuel injection parts | 1 |
| Engineering workshop and hydraulics | 1 |
| Storage and materials-handling systems | 1 |
| Diesel engines, parts and service | 1 |
| Tool and industrial supplies | 1 |
| Same-day courier | 1 |
| Commercial real estate agency | 1 |
| Truck sales, hire and finance | 1 |
| Generator enclosures and power systems | 1 |
| Automotive aftermarket driveline parts and services | 1 |
| Drivetrain, engine and transmission supply and service | 1 |
| Crane hire and access equipment | 1 |
| Pump manufacturing | 1 |
| Electrical supplies | 1 |
| Electrical, fire and biomedical compliance testing | 1 |
| LPG supply | 1 |
| Switchboards and control panels | 1 |
| Office supplies retailer | 1 |
| Commercial solar and batteries | 1 |
| Industrial batteries and stored energy | 1 |
| Electrical, communications & energy services | 1 |
| Aftermarket diesel engine parts | 1 |
| Engine and vehicle engineering | 1 |
| Engine systems & filtration supply/fabrication | 1 |
| Fuel infrastructure and petroleum services | 1 |
| Fabrication and machining | 1 |
| Electrical, refrigeration and solar | 1 |
| Credit bureau and data analytics | 1 |
| Fire safety equipment and services | 1 |
| Diesel servicing and truck parts | 1 |
| Fire protection and safety services | 1 |
| Fire systems and electrical contracting | 1 |
| Electrical and solar contracting | 1 |
| Security systems installation and service | 1 |
| Fire safety services | 1 |
| Expense and payment management software (SaaS) | 1 |
| Crane hire & heavy lifting | 1 |
| Fuel tank cleaning and fuel additives | 1 |
| Solar and electrical services | 1 |
| Compressors, vacuum and blowers | 1 |
| Generator sets | 1 |
| Crane hire / lifting | 1 |
| Towing and heavy recovery | 1 |
| Earthmoving and quarry products | 1 |
| Timber flooring and noise and vibration control | 1 |
| General freight and interstate haulage | 1 |
| Building services (HVAC, fire, electrical, BMS) | 1 |
| Mining parts and component remanufacturing | 1 |
| Allison transmission parts and service | 1 |
| Plumbing and drainage | 1 |
| Concrete, quarry and asphalt | 1 |
| Cable assemblies and wiring harnesses | 1 |
| Safety, industrial and workwear supply | 1 |
| Low-voltage electrical equipment manufacturing | 1 |
| Tool kits and tool control systems | 1 |
| Diesel injection repair and supply | 1 |
| Heavy vehicle repairs and parts | 1 |
| High voltage and electrical services | 1 |
| Heavy equipment sales and support (mining and construction) | 1 |
| Heavy haulage & transport | 1 |
| Water treatment and industrial cleaning | 1 |
| Noise control products | 1 |
| Electronic security systems | 1 |
| Vocational training (RTO) | 1 |
| Electrical and mechanical contracting and engineering | 1 |
| Motor vehicle and truck dealership | 1 |
| Electricity retailer | 1 |
| Security systems integration | 1 |
| Overhead crane and hoist manufacturing | 1 |
| Occupational health services | 1 |
| Trailer manufacturing and sales | 1 |
| Radiator repairs | 1 |
| Contract logistics and fleet | 1 |
| Waterfront and general haulage | 1 |
| Specialist and racing fuels | 1 |
| Hydraulic repair, sales and hire | 1 |
| Trades and building contracting | 1 |
| Recruitment and workforce solutions | 1 |
| Heavy vehicle towing | 1 |
| Elevators, escalators & building access | 1 |
| Professional services (audit, tax, advisory, consulting) | 1 |
| Electrical switchgear | 1 |
| Building surveying and certification | 1 |
| Civil and building construction | 1 |
| Cooling and heat transfer products | 1 |
| Industrial coatings and paint manufacturing | 1 |
| Switchboard manufacturing | 1 |
| Transport, logistics and rural supplies | 1 |
| Fire safety and compliance services | 1 |
| Diesel injection repair and parts | 1 |
| Optical retail | 1 |
| Trucking and freight forwarding | 1 |
| Multi-franchise car dealership | 1 |
| Truck parts and repairs | 1 |
| Mining services and earthmoving | 1 |
| Mining and civil plant maintenance | 1 |
| Engineered exhausts and thermal covers for heavy equipment | 1 |
| Line-haul freight | 1 |
| Mining equipment machining and rock drill rebuilds | 1 |
| Staffing and recruitment | 1 |
| Engineering services | 1 |
| Truck and trailer parts distribution | 1 |
| Waste removal | 1 |
| Alternator sales and support | 1 |
| Mechanical, HVAC and solar services | 1 |
| On-demand and dedicated truck transport | 1 |
| Precision engineering and contract manufacturing | 1 |
| Industry association (mining) | 1 |
| Mobile fuel and lubricant delivery | 1 |
| Water management engineering | 1 |
| Hydraulic and industrial hose | 1 |
| Heavy towing, salvage and truck repairs | 1 |
| Freight and haulage | 1 |
| Apprenticeship employment & training | 1 |
| Axial fans (industrial cooling/ventilation) | 1 |
| Electrical engineering and equipment refurbishment | 1 |
| Security guards and alarm and CCTV installation | 1 |
| Heavy vehicle accident repairs | 1 |
| Heavy-duty exhaust manufacture and supply | 1 |
| Exhaust and emissions products | 1 |
| Compressors and pressure systems | 1 |
| Dredging and civil construction | 1 |
| Electrical contracting and technology | 1 |
| Diesel engine servicing and rebuilds | 1 |
| Torque tools and calibration | 1 |
| Port logistics, transport and warehousing | 1 |
| Industrial and diesel engine equipment | 1 |
| Heavy towing and recovery | 1 |
| Water and sewerage utility | 1 |
| Industrial radiator and heat transfer servicing | 1 |
| Truck dealership (Western Star) | 1 |
| Mine support and auto electrical services | 1 |
| Truck and tractor repairs | 1 |
| Cleaning products and paint supplies | 1 |
| Fire protection systems | 1 |
| Crane truck hire and transport | 1 |
| Energy retail and generation | 1 |
| Remote and off-grid power | 1 |
| Radiators and cooling systems | 1 |
| Transport and logistics | 1 |
| Site-based safety and emergency services | 1 |
| Bulk fuel storage tanks and dispensing | 1 |
| Road freight and distribution | 1 |
| Pipeline and industrial supplies | 1 |
| Electrical, high voltage and substation construction | 1 |
| Wireless distribution and systems integration | 1 |
| Diesel generators and lighting towers | 1 |
| Fire alarm and essential safety systems | 1 |
| Courier and taxi truck services | 1 |
| Earthmoving and excavation | 1 |
| Pump servicing and sales | 1 |
| Road freight industry association | 1 |
| Industrial MRO online supplier | 1 |
| Crane and forklift hire | 1 |
| Commercial cleaning and maintenance | 1 |
| Engine reconditioning tools distributor | 1 |
| Commercial construction | 1 |
| Seals manufacture | 1 |
| Sheds and trailers manufacturing | 1 |
| Industrial parts washer manufacturing | 1 |
| General and dangerous goods freight | 1 |
| Bearings and power transmission supplies | 1 |
| Marine and rigging hardware | 1 |
| Security systems and alarms | 1 |
| Truck and trailer accident repair | 1 |
| Heavy vehicle accident repair | 1 |
| Workplace and road safety retail and hire | 1 |
| Building automation and electrical services | 1 |
| Battery wholesale and warranty | 1 |
| Battery sales and replacement | 1 |
| Fire safety and safety management | 1 |
| Shipping container hire, sales and logistics | 1 |
| Marketing and directories | 1 |
| Facility management and commercial cleaning | 1 |
| Workplace safety signs and labels | 1 |
| Accounting and advisory | 1 |
| Heavy haulage | 1 |
| Fire protection and safety | 1 |
| Plastic and rubber product protection manufacturing | 1 |
| Truck dealership (IVECO) | 1 |
| Waste handling and recycling machinery | 1 |
| Occupational health and general medicine | 1 |
| Diesel mechanical repairs | 1 |
| General freight and storage | 1 |
| Heavy vehicle dealer or workshop | 1 |
| Industrial spray nozzles and washdown equipment | 1 |
| Non-profit first aid, training and event health services | 1 |
| Farm machinery and pump repairs | 1 |
| Crane sales, rental and maintenance | 1 |
| Crane, rigging and dogging services | 1 |
| Transformer manufacturing | 1 |
| Pumps and rotating equipment services | 1 |
| Steel fabrication and supplies | 1 |
| Industrial tool retail and wholesale | 1 |
| Materials-handling equipment and heavy engineering | 1 |
| Freight and express transport | 1 |
| Community radio | 1 |
| Truck and trailer repairs, servicing and parts | 1 |
| Employee wellbeing and assistance programs | 1 |
| High-pressure cleaning and field maintenance | 1 |
| Heavy vehicle towing, recovery and repair | 1 |
| Heavy truck and trailer parts | 1 |
| Apprentice and trainee employment | 1 |
| Fire protection for mining and heavy industry | 1 |
| Generator supply and hire | 1 |
| Industry association for women in transport | 1 |
| Tyre sales and fitting | 1 |
| Cable manufacturing | 1 |
| Industry association | 1 |
| Heavy vehicle parts, rebuilds and custom Peterbilt trucks | 1 |
| IT solutions and managed services | 1 |
| Motorcycle and powersports dealer | 1 |
| Fabrication, mobile plant maintenance and field service | 1 |
| Equipment and container hire | 1 |
| Spray painting, sandblasting and powder coating | 1 |
| Truck dismantling and used parts | 1 |
| Express delivery and logistics | 1 |
| Automotive refinish paint | 1 |
| Customs brokerage and freight cartage | 1 |
| Roller doors, installation and repairs | 1 |
| Workplace and material handling equipment | 1 |
| Bulk and pipe haulage | 1 |
| Critical digital infrastructure (power and cooling) | 1 |
| Power generation, maintenance and spare parts | 1 |
| High-voltage power systems engineering | 1 |
| Crane hire and rigging | 1 |
| Motor dealership (cars and trucks) | 1 |
| Heavy vehicle towing and recovery | 1 |
| Trucking and warehousing | 1 |
| Industrial supplies | 1 |
| Contract steel, stainless and aluminium fabrication | 1 |
| Overhead gantry crane manufacture, installation, inspection and repair | 1 |
| Car dealership | 1 |
| Waste collection | 1 |
| Truck dealer and workshop | 1 |
| Marine and diesel repairs | 1 |
| Caterpillar dealer | 1 |
| Plant modification and fabrication | 1 |
| Flat-top, oversize and general freight haulage | 1 |
| Security and home automation installation | 1 |
| Instant boiling and chilled water systems | 1 |
| Hydraulic components, design, repair and maintenance | 1 |

## 7. Small and mid-size companies

These are the companies most likely to become clients of a small software team. For each, the profile lists how the business works and where software could help. The opportunity notes are inferences from public descriptions, not statements by the companies.

| Company | Size | Sector | HQ | Confidence |
|---|---|---|---|---|
| [A F Gason Pty Ltd (Gason)](../research/af-gason-pty-ltd-e0764.md) | Mid (estimated 51 to 200 employees) | Agricultural machinery and steel manufacturing | Ararat VIC | Medium |
| [A Grade Auto Electrics Pty Ltd](../research/a-grade-auto-electrics-pty-ltd-e0167.md) | Small | Auto electrical and air conditioning | Acacia Ridge QLD | Low |
| [A-FLO Equipment](../research/a-flo-equipment-pty-ltd-e0166.md) | Mid | Lubrication and fluid-handling equipment | Laverton North VIC | Medium |
| [A. Noble & Son Limited (Nobles)](../research/a-noble-son-ltd-e1598.md) | Mid | Lifting and rigging equipment, testing and inspection | Branches in Victoria, NSW, WA, Qld and SA | Medium |
| [A1 BatteryPro (match from the trading name; Batsec link unconfirmed)](../research/batsec-pty-ltd-t-as-a1-batterypro-e0114.md) | Small to mid | Battery sales and solar installation | Mackay QLD with a Townsville-area (Mount Louisa) branch | Low |
| [A1 Shopfitters Pty Ltd (A One Shopfitters)](../research/a1-shopfitters-pty-ltd-e0115.md) | Small | Shopfitting and cabinetmaking | Browns Plains (Brisbane) QLD | Low |
| [AAA Exhausts & Fabrications](../research/aaa-exhausts-and-fabrications-e0116.md) | Small | Exhausts and custom fabrication | Paget (Mackay) QLD | Low |
| [ABC Heavy Engineering (Australian Bearings Corporation Pty Ltd)](../research/australian-bearings-corporation-pty-e0123.md) | Small to mid-size | Heavy engineering and component repair | Mackay, Queensland | Low |
| [ABMARC (domain differs: abmarc.com.au)](../research/abmarc-pty-ltd-e0127.md) | Small | In-field vehicle testing, including ADAS and autonomous vehicle testing | Wensleydale VIC | Low |
| [ACR Complete Hire Pty Ltd (Advanced Cranes)](../research/acr-complete-hire-pty-ltd-t-a-advanc-e0158.md) | Mid | Crane hire and transport | Victoria (Ballarat, Melbourne, Geelong) | Medium |
| [ADE Power (PBE Group)](../research/ade-power-pty-ltd-e1661.md) | Mid | Generator and switchgear enclosures and power solutions | Tomago NSW and Rutherford | Low |
| [AECAA Pty Ltd (formerly K.T. Cable Accessories; trading names include AE4A, Alanco Australia, The Buyers Warehouse)](../research/aecaa-pty-ltd-e0163.md) | Unknown | Automotive electrical and 4WD accessories | Not confirmed | Low |
| [AJ Blunt Painting Contractors](../research/aj-blunt-painting-contractors-pty-lt-e0189.md) | Small to mid | Painting contractor (residential, commercial, heritage, government) | Adelaide SA | Low |
| [AJM Transport (NSW) Pty Ltd](../research/ajm-transport-nsw-pty-ltd-e0190.md) | Mid (fleet of 100-plus trailers) | Overnight express road freight | Newcastle region NSW | Medium |
| [AMA Group Solutions Pty Ltd (subsidiary of AMA Group Limited)](../research/ama-group-solutions-pty-ltd-e0218.md) | Large (part of an ASX-listed group) | Automotive aftercare and accessories | Australia | Medium |
| [AMC Commercial Cleaning](../research/amc-commercial-cleaning-wa-pty-ltd-e0221.md) | Mid | Commercial cleaning | Perth WA (group head office listed in Victoria or Queensland) | Low |
| [AMCAP (formerly Skipper Transport Parts)](../research/amcap-skipper-transport-parts-e0220.md) | Mid | Auto and industrial parts distribution | Welshpool WA | Medium |
| [AMCOSH Pty Ltd](../research/amcosh-pty-ltd-e0222.md) | Small (1 to 10 staff per directories) | Occupational health and hygiene consulting | Werribee VIC | Medium |
| [AMDA Foundation Limited (formerly Aerospace Australia Limited)](../research/amda-foundation-limited-e0223.md) | Not-for-profit | Aviation and defence events | North Geelong VIC | Medium |
| [AME Systems](../research/ame-systems-vic-pty-ltd-e0224.md) | Mid to large (estimated 101 to 500 employees) | Wiring harness and electrical assembly manufacturing | Ararat VIC | Medium |
| [AMPAC Debt Recovery](../research/ampac-debt-recovery-vic-pty-ltd-e0112.md) | Small to mid | Commercial debt recovery | Sydney NSW with offices in Perth and Melbourne (per listings) | Low |
| [APC Group Pty Ltd, trading as APC Storage Technology (match from the sheet's domain)](../research/apc-storage-solutions-pty-ltd-e0236.md) | Mid | Storage systems manufacturing (office and warehouse) | Perth WA with offices in NSW, QLD and VIC | Medium |
| [APS Industrial Pty Ltd](../research/aps-industrial-pty-ltd-e0244.md) | Mid | Electrical and industrial automation distribution | Rowville VIC with branches in Sydney, Brisbane, Adelaide and Perth | Good |
| [Able Door Services](../research/able-door-services-nsw-pty-ltd-e0125.md) | Small | Industrial and commercial doors | Wetherill Park NSW | Medium |
| [Able Scale Co. Pty Ltd](../research/able-scale-co-p-l-e0126.md) | Mid | Weighing equipment sales, hire, calibration and repair | Thomastown VIC (national service) | Good |
| [Absolute Enterprises](../research/absolute-enterprises-e0128.md) | Small | Heavy equipment engineering, cooling and line boring | Mackay QLD | Low |
| [Absorb Environmental Solutions](../research/absorb-environmental-solutions-e0129.md) | Small to mid (estimated 21 to 50 employees) | Spill response and environmental compliance | Australia (location not confirmed) | Low to medium |
| [Abstract Industries Pty Ltd](../research/abstract-industries-pty-ltd-e0130.md) | Unknown | Electrical, air conditioning and energy services (inferred from trading names) | NSW (registry postcode 2750) | Low |
| [Accumax Global Pty Ltd](../research/accumax-global-pty-ltd-e0135.md) | Small | Spill control and workplace safety supplies | Canning Vale WA | Low |
| [Acecom NT (AceCom Fire & Security)](../research/acecom-nt-pty-ltd-e0137.md) | Small | Fire protection, electronic security, data and nurse-call systems | Darwin and Alice Springs NT | Medium |
| [Aceit Transport Solutions Pty Ltd (trading as Aceit Couriers)](../research/aceit-transport-solutions-pty-ltd-e0138.md) | Small | Courier and freight forwarding | Australia (location not confirmed) | Low |
| [Activewest Real Estate (name match; domain differs)](../research/active-west-pty-ltd-t-as-activewest-e0143.md) | Small | Real estate agency | Geraldton WA | Low |
| [Actiwork Pty Ltd (trading as Actiwork FFE)](../research/actiwork-pty-ltd-e0144.md) | Small | Industrial workstations, storage cabinets and furniture | Australia | Low |
| [Adelaide Bitumen](../research/adelaide-bitumen-contractors-e0147.md) | Small | Asphalt and bitumen paving | Cavan SA | Medium |
| [Adtrans Truck Centre](../research/adtrans-truck-centre-e0156.md) | Mid-size | Truck dealership | Victoria and NSW | Medium |
| [Advantech Australia Pty Limited](../research/advantech-australia-pty-ltd-e0160.md) | Mid | Industrial computing and IoT hardware | Dingley VIC | Medium |
| [Agrifac Australia Pty Ltd](../research/agrifac-australia-pty-ltd-e0173.md) | Small | Self-propelled crop sprayers | North Adelaide SA | Medium |
| [Air Automation Group](../research/air-automation-group-pty-ltd-e0179.md) | Small | Pneumatics and compressed air | Australia | Medium |
| [Air Brake Corporation of Australia Pty Ltd](../research/air-brake-corporation-e0180.md) | Small to mid-size | Truck, bus and trailer brake systems supply | Hornsby, NSW | Low |
| [Air Energy Pty Ltd](../research/air-energy-pty-ltd-e0181.md) | Small | Compressed air equipment | Knoxfield VIC | Low |
| [Air Liquide Australia Limited](../research/air-liquide-australia-ltd-e0185.md) | Large (about 620 employees per a modern slavery statement; IBISWorld gives 288) | Industrial and medical gases | Australia (national) | Good |
| [Air Powered Services Pty Ltd](../research/air-powered-services-pty-ltd-e0186.md) | Small | Compressed air sales and rental | Tullamarine VIC | Medium |
| [Air Radiators](../research/air-radiators.md) | Mid-size | Industrial & engineering | Lara VIC | Medium |
| [Akras Industries](../research/akras-industries-e0192.md) | Small | Custom metal machinery manufacturing | Dandenong South VIC | Low |
| [Albert Smith Signs (Albert Smith Group)](../research/albert-smith-signs-pty-ltd-e0265.md) | Mid | Signage and brand fit-outs | Bulimba, Brisbane QLD | Medium |
| [Aletek Pty Ltd](../research/aletek-pty-ltd-e0195.md) | Mid (estimated 51 to 200 employees) | Exhaust and noise-control manufacturing | Bundaberg QLD | Medium |
| [Alfa Fabrication (probable match)](../research/alfa-enterprises-pty-ltd-t-as-alfa-f-e0196.md) | Small to mid | Metal fabrication and machining | Welshpool WA | Low |
| [All Lifting](../research/all-lifting-safety-pty-ltd-e0205.md) | Mid to large (national) | Lifting, rigging and height safety | Melbourne VIC with branches in Sydney, Brisbane and Newcastle | Good |
| [All Metal Solutions](../research/all-metal-solutions-pty-ltd-e0206.md) | Small | Engineering & fabrication | Mackay (Paget), QLD | Medium |
| [Allight Pty Ltd](../research/allight-pty-ltd-e0203.md) | Mid | Mobile lighting towers and power equipment | Landsdale (Perth) WA | Medium |
| [Allstate Pest Control Pty Ltd](../research/allstate-pest-control-pty-ltd-e0207.md) | Small to mid-size | Pest control | Adelaide, SA | Good |
| [Alltraders](../research/alltraders-pty-ltd-e0210.md) | Small (estimates range 10 to 49) | Online business and software (unclear) | Wayville SA (directory) | Low |
| [Alpha Fire Protection](../research/alpha-fire-protection-pty-ltd-e0214.md) | Small | Fire protection services | Coorparoo QLD | Low |
| [Amare Safety](../research/amare-safety-pty-ltd-e0219.md) | Mid | Personal protective equipment and workplace safety | Victoria, with sites also listed in WA and NSW | Low to medium |
| [Anabelle Bits Pty Ltd, trading as ASI Solutions](../research/anabelle-bits-pty-ltd-e0268.md) | Mid | IT hardware, software and services | Botany NSW | Medium |
| [Anchor Safe](../research/anchor-safe-systems-pty-ltd-e0230.md) | Small to mid (estimates range 11 to 100) | Height safety systems and inspections | Albury NSW (per directories) | Low |
| [Apave Australia Pty Ltd (trading as IRISNDT)](../research/apave-australia-pty-ltd-e0929.md) | Large (part of Apave Group) | Non-destructive testing and asset integrity inspection | Offices in Sydney, Brisbane, Perth, Melbourne and Newcastle | Good |
| [Apollo Engineering Pty Ltd](../research/apollo-engineering-pty-ltd-e0241.md) | Mid (50 or more employees by award category) | Industrial equipment manufacturing and fabrication | Tamworth NSW | Medium |
| [Aquasol Pty Ltd](../research/aquasol-pty-ltd-e0245.md) | Small to mid | Water treatment design and chemicals | Malaga WA | Medium |
| [Archive Management Company QLD Pty Ltd](../research/archive-management-company-qld-pty-l-e0251.md) | Small to mid | Document scanning, storage and records management | Meadowbrook QLD (listing; registry area differs) | Low |
| [Arkon Auto Electrical & Instruments Pty Ltd](../research/arkon-auto-electrical-e0255.md) | Small | Auto electrical | Wodonga VIC | Medium |
| [Arptech Pty Ltd](../research/arptech-pty-ltd-e0256.md) | Small | Rapid prototyping and engineering prototypes | Mulgrave VIC | Low |
| [Aspel Cleaning Equipment](../research/aspel-cleaning-equipment-e0269.md) | Small | Cleaning equipment sales and rental | Australia (city not confirmed) | Low |
| [Assemco Pty Ltd](../research/assemco-pty-ltd-ces-e0264.md) | Small to mid | Contract assembly and manufacturing outsourcing | Croydon South VIC (other listings say Kilsyth) | Low to medium |
| [Asset Management Engineers Pty Ltd (AME)](../research/asset-management-engineers-pty-ltd-e0271.md) | Small | Plant inspection and certification | Belmont (Perth) WA | Good |
| [Asset Plant & Machinery Pty Ltd](../research/asset-plant-machinery-australia-nz-e0272.md) | Small | Metalworking and workshop machinery | Dandenong South VIC | Medium |
| [Asset Security Concepts Pty Ltd](../research/asset-security-concepts-pty-ltd-e0261.md) | Small | Security systems | Silverwater NSW (listings conflict) | Low |
| [Associated Cleaning](../research/associated-cleaning-services-pty-ltd-e0273.md) | Mid | Commercial cleaning | Australia (city not confirmed) | Low |
| [Assured Environmental](../research/assured-environmental-pty-ltd-e0274.md) | Mid | Environmental monitoring and consulting | Tennyson QLD with a Sydney office | Medium |
| [Assured Learning Australia Pty Ltd](../research/assured-learning-australia-e0275.md) | Small | Vocational training (automotive) | Perth WA | Low |
| [Asteg (match unconfirmed)](../research/asteg-engineering-supplies-melbour-e0215.md) | Small to mid | Machine tools and engineering supplies | Croydon Park SA listed; Melbourne branch not confirmed | Low |
| [Atlas Tooling](../research/atlas-tooling-pty-ltd-e0276.md) | Small | Tool and die making and CNC machining | Braeside VIC | Low |
| [Attaché Software Australia Pty Ltd (Access Group)](../research/attache-software-australia-pty-ltd-e1212.md) | Mid | Accounting and payroll software | Australia (head office listings conflict: Port Macquarie, Macquarie Park, North Sydney) | Medium |
| [AusHealth Corporate Pty Ltd (formerly MedVet Science Pty Ltd)](../research/aushealth-corporate-pty-ltd-e0289.md) | Mid | Health services and training | Underdale SA | Medium |
| [Auscoast Fire Services Pty Ltd](../research/auscoast-fire-services-e0287.md) | Small (estimated 21 to 50 employees) | Fire protection design, installation and servicing | Carrara, Gold Coast QLD | Low to medium |
| [Ausplumb (NT) Pty Ltd](../research/ausplumb-nt-p-l-e0291.md) | Small | Plumbing | Winnellie (Darwin) NT | Low |
| [Austab Labels Pty Ltd (Austab, Austab Printer Labels)](../research/austab-labels-pty-ltd-e0294.md) | Small to mid | Label manufacturing | Altona North VIC | Low |
| [Austec Industrial Engineering (trading as Austec Engineering)](../research/austec-industrial-engineering-e1214.md) | Small | Metal fabrication and machining | Queanbeyan West NSW | Medium |
| [Australia Wide Personnel Pty Ltd](../research/australia-wide-personnell-unit-trust-e0301.md) | Mid | Recruitment, labour hire and outplacement | Mt Waverley VIC with offices in Melbourne and Sydney | Medium |
| [Australian Access Hire](../research/australian-access-hire-pty-limited-e0286.md) | Small | Access equipment hire | Prestons NSW (listings conflict) | Low |
| [Australian Access Hire (AAH)](../research/australian-access-hire-pty-ltd-e0119.md) | Mid | Elevated work platform and access equipment hire | Sydney NSW with branches in Brisbane and Perth | Medium |
| [Australian Hydrogen Council (formerly Hydrogen Mobility Australia)](../research/australian-hydrogen-council-e0823.md) | Industry body (100-plus members) | Industry peak body (hydrogen) | Australia | Medium |
| [Australian Inhibitor Pty Ltd](../research/australian-inhibitor-pty-ltd-e0299.md) | Small | Corrosion protection products | Dandenong South VIC | Medium |
| [Australian Network on Disability (now Australian Disability Network)](../research/australian-network-on-disability-e0232.md) | Not-for-profit | Not-for-profit membership body (disability inclusion) | Australia | Good |
| [Australian Rail Technology Pty Ltd](../research/australian-rail-technology-e0247.md) | Small (estimated 21 to 50 employees) | Rail electro-technology and systems integration | Asquith NSW | Medium |
| [Australian Sweeper Corporation Pty Ltd (trading name Australian Sweeper Company), probable match](../research/australian-sweeper-company-e1944.md) | Mid | Industrial and commercial floor sweepers and scrubbers | Sunshine West VIC with branches in other states (per directories) | Low to medium |
| [Australian Trucking Association](../research/australian-trucking-association-act-e2045.md) | Small to mid-size | Industry association (trucking) | Forrest, ACT | Good |
| [Auto Electrical Imports Pty Ltd (AEI)](../research/auto-electrical-imports-e0164.md) | Small to mid-size | Auto electrical, lighting and safety products distribution | Queensland (started in Cleveland, QLD) | Medium |
| [Automatic Solutions (gate and door automation)](../research/automatic-solutions-e0307.md) | Small to mid | Gate, door and access control automation | Listings differ (Canning Vale WA and Underwood QLD) | Low |
| [B.E. Switchcraft Pty Ltd](../research/be-switchcraft-pty-ltd-e0340.md) | Small | Switchboard design and manufacture | South Australia | Medium |
| [B.K. Sales Australia Pty Ltd (trading as BK Sales Australia)](../research/b-k-sales-australia-p-l-e1094.md) | Small | Distribution of safety cutting tools (inferred from the Martor link) | Dandenong South or Pakenham VIC (listings differ) | Low |
| [BAC Systems](../research/bac-systems.md) | Small to mid-size | Industrial & engineering | Glendenning NSW | Medium |
| [BKM Custom Fabrication](../research/bkm-custom-fabrication-sa-pty-ltd-e0349.md) | Small | Custom metal fabrication | South Australia | Low |
| [BPP Electrics Pty Ltd (trades as Alpha Electrics)](../research/bpp-electrics-pty-ltd-t-a-alpha-elec-e0213.md) | Mid | Electric motor supply and repair | Camdale (Burnie) TAS | Medium |
| [BWS Industries (B.W.S Industries)](../research/bws-industries-pty-ltd-e0394.md) | Small to mid | Steel fabrication and engineering | Melbourne VIC (Bayswater area) | Low to medium |
| [Backsafe Australia (the sheet's domain points to it; the exact entity was not confirmed)](../research/backsafe-global-pty-ltd-e0312.md) | Mid | Materials handling, safety and storage equipment | Perth WA head office with a Sydney sales office | Medium |
| [Baldwin Industrial Systems](../research/baldwin-industrial-systems-pty-ltd-e0316.md) | Small to mid | Industrial water treatment equipment | Cardiff NSW | Low |
| [Barnes Auto Co](../research/barnes-auto-co-australia-pty-ltd-e0320.md) | Small | Truck and auto parts | Burpengary QLD | Low |
| [Barrier Group Pty Ltd (formerly Barrier Security Products)](../research/barrier-group-e0322.md) | Mid | Workplace and pedestrian safety products | Geelong VIC; Australia and New Zealand | Medium |
| [Barry Allen Electrical Services](../research/barry-allen-electrical-services-pty-e0313.md) | Small | Electrical contracting | Bunbury WA | Low |
| [Bartel Trailers (match from the sheet's domain)](../research/bartel-kampers-pty-ltd-e0325.md) | Small | Custom trailers and camper trailers | Mount Louisa QLD | Low |
| [Battery Specialties Australia (BSA group), probable match](../research/battery-specialties-nsw-p-l-e0379.md) | Mid | Battery supply and custom battery packs | Sydney NSW (Moorebank or Condell Park per listings), with other states | Low |
| [Baystar Express Pty Ltd (trades as Star Hygiene)](../research/baystar-express-pty-ltd-e1908.md) | Small | Washroom hygiene supplies | Australia | Medium |
| [Beaut Vans Courier Services](../research/beaut-vans-courier-services-e0334.md) | Small | Courier | Ulverstone TAS | Low |
| [Bell & Orders Pty Ltd](../research/bell-orders-pty-ltd-e0335.md) | Small | Generators and welding equipment supply | Heidelberg West, Victoria | Low |
| [Benbri Air and Fluid Systems](../research/benbri-air-fluid-systems-e0337.md) | Small | Hydraulics, pneumatics and fuel equipment services | Slade Point (Mackay) QLD | Low |
| [Bez Engineering Pty Ltd](../research/bez-engineering-pty-ltd-e0341.md) | Small | Engineering support and steel fabrication | Karratha WA | Medium |
| [Bicknells Transport](../research/bicknells-transport.md) | Small | Transport & trucks | Goulburn Valley VIC | Low |
| [Big Ass Fans Australia](../research/big-ass-fans-australia-pty-ltd-e0344.md) | Mid | Large industrial and residential ceiling fans | Eagle Farm, Brisbane QLD | Medium |
| [Bintech Systems](../research/bintech-systems-pty-ltd-e0345.md) | Small | Process control and tank level instruments | Thomastown or Bundoora VIC (listings differ) | Low to medium |
| [Bishops Transport](../research/g-bishops-transport-services-e0033.md) | Small to mid-size | Road freight | Forrestfield, WA | Medium |
| [Bizmatrix Pty Ltd](../research/bizmatrix-pty-ltd-e0347.md) | Unknown | Not confirmed | Albany Creek QLD (contact record) | Low |
| [Black Diamond Group (Australia, relation to the Canadian listed group unconfirmed)](../research/black-diamond-group-limited-e0350.md) | Mid | Modular buildings and workforce accommodation | Stapylton QLD, with offices in VIC and WA | Low to medium |
| [Black Truck Sales](../research/black-truck-sales-qld-e0353.md) | Mid-size | Truck and machinery dealer | Toowoomba QLD | Medium |
| [Blacklocks Truck Centre](../research/blacklocks-truck-centre-e0351.md) | Small | Heavy vehicle service | Wodonga VIC | Low |
| [Blackrock Electrical (name match only)](../research/blackrock-electrical-contractors-pty-e0352.md) | Small | Electrical contracting | Alexandria NSW (directory) | Low |
| [Blenners Transport](../research/blenners-transport-qld-p-l-e0354.md) | Mid | Freight and refrigerated transport | Tully and Townsville, north Queensland | Medium |
| [Blue Lake Vehicles (trust), trading under Mount Gambier vehicle names](../research/blue-lake-vehicles-pty-ltd-t-a-mount-e1136.md) | Small to mid | Truck, vehicle sales and paint and panel | Mount Gambier SA | Low |
| [Border Lifting and Safety](../research/border-lifting-safety-pty-ltd-e0362.md) | Small | Lifting, rigging and height safety | Wodonga VIC | Low |
| [Bottomline Technologies (Aust) Pty Ltd, Australian arm of Bottomline Technologies](../research/bottomline-technologies-aust-pty-l-e1234.md) | Large (group) | Payments and financial software | Sydney (Pyrmont) | Medium |
| [Brianna Tilt Trays & Towing Pty Ltd](../research/brianna-tilt-trays-towing-pty-ltd-e0369.md) | Mid | Heavy vehicle towing and repair | Burnie TAS | Medium |
| [Briteways Painting (Briteways Painting and Decorating)](../research/briteways-pty-ltd-e0373.md) | Small | Residential and commercial painting | Camira, Brisbane QLD | Low |
| [Broome Diesel & Hydraulic Service (BDHS)](../research/broome-diesel-hydraulic-service-e1242.md) | Small | Diesel and hydraulic workshop | Broome WA | Medium |
| [Building & Industrial Supplies Group Pty Limited](../research/building-industrial-supplies-group-e0359.md) | Small to mid-size | Building and industrial supplies / fasteners | Australia (state not confirmed) | Low |
| [Building & Industrial Supplies Group Pty Limited (BISG)](../research/building-industrial-supplies-group-e0647.md) | Mid | Industrial and building supplies | Queensland (Emerald branch) | Medium |
| [Building and Industrial Supplies Group Pty Limited (BISG)](../research/building-industrial-supplies-group-e0346.md) | Mid | Building, fasteners and industrial supplies | NSW (registered location 2151) | Low |
| [Bulk Fuel Australia Pty Ltd](../research/bulk-fuel-australia-pty-ltd-e0383.md) | Mid | Bulk fuel supply and fuel cards | Queensland (Salisbury or Rocklea per sources) | Medium |
| [Bunbury Water Corporation, trading as Aqwest](../research/aqwest-bunbury-water-corporation-e0246.md) | Government owned | Water utility (potable supply) | Bunbury WA | Good |
| [Buronga Truck Sales and Service](../research/buronga-truck-sales-service-p-l-e2055.md) | Small | Truck sales and service | Buronga NSW (registry) | Low |
| [Burwell Technologies (listed as Burwell Group at burwell.com.au)](../research/burwell-technologies-pty-ltd-e0387.md) | Small to mid | Surface preparation and air blast equipment | Revesby NSW | Low to medium |
| [Bus and Coach Industrial Association (NSW), part of BusNSW](../research/bus-and-coach-industrial-association-e0389.md) | Mid | Industry association for bus operators | North Parramatta NSW | Good |
| [Butler's Mechanical](../research/butlers-mechanical-pty-ltd-e0390.md) | Small | Mechanical repair and hydraulics installation | Port Augusta region SA | Low |
| [Butterfields Services (Aust), probable match](../research/butterfields-services-pty-ltd-e0391.md) | Small to mid | Air conditioning, plumbing and electrical services | Underdale SA | Low |
| [C and K MacNab Concreting (name match only)](../research/c-k-macnab-concreting-pty-ltd-e1067.md) | Small | Concreting | Mackay region QLD | Low |
| [C2C Mine Maintenance](../research/c2c-mine-maintenance-pty-ltd-e0395.md) | Small | Mine maintenance services | Paget (Mackay) QLD | Low |
| [CBC Australia (Consolidated Bearing Co)](../research/cbc-australia-consolidated-bearing-co.md) | Mid-size | Industrial supply | Australia-wide | Medium |
| [CBCH (domain linked to CBCH Crane Hire; owner unclear)](../research/cbch-pty-ltd-e0425.md) | Small to mid (11 to 50 per one profile) | Crane hire (per one profile) | Not confirmed | Low |
| [CDA Eastland Trade Supplies (CDAETS)](../research/cda-eastland-trade-supplies-pty-ltd-e0430.md) | Mid | Construction and industrial trade supplies | Newcastle NSW head office, with branches across NSW and QLD | Good |
| [CMTP (packaging and timber; entity unclear)](../research/cmtp-pty-ltd-e0041.md) | Mid | Pallets and crates, plus pine sawmill and treated timber | Victoria and Tasmania (Branxholm sawmill) | Low |
| [CMV Truck & Bus](../research/cmv-truck-bus.md) | Mid-size | Transport & trucks | Victoria (Derrimut and seven other sites) | Medium |
| [COR Cooling](../research/cor-engineered-cooling-pty-ltd-e0498.md) | Small to mid-size | Industrial cooling and heat exchange | Rutherford, NSW (Hunter region) | Medium |
| [CSE Crosscom Pty Ltd](../research/cse-crosscom-pty-ltd-e0524.md) | Mid | Critical communications and telecommunications systems | Port Melbourne VIC | Medium |
| [CV Check Limited (UK)](../research/cv-check-limited-e0533.md) | Small | Pre-employment screening | Newton Abbot, Devon, England | Low to medium |
| [Cablewise Electrical and Communications Pty Ltd](../research/cablewise-electrical-communication-e0397.md) | Small | Electrical and communications cabling | Western Australia (postcode 6090) | Low |
| [Cairns Cleaning Contractors Pty Ltd (trustee for a trust; related to Abelia Cleaning)](../research/cairns-cleaning-contractors-e0399.md) | Small | Commercial cleaning | Aeroglen (Cairns) QLD | Medium |
| [Cairns Sim Trans](../research/cairns-sim-trans-pty-ltd-e0400.md) | Small | Marine transmissions, diesel engines and generator hire | Portsmith, Cairns QLD | Low |
| [Camerons Electrical Cables & Accessories (CECA) Pty Ltd](../research/camerons-electrical-cables-accesso-e0434.md) | Small | Electrical cable supply | Geebung (Brisbane) QLD | Low |
| [Campbell's Janitor Supplies Pty Ltd (trades as The Goods)](../research/campbells-janitor-supplies-pty-ltd-e1992.md) | Mid | Janitorial and facility supplies | Rivervale WA | Medium |
| [Canberra Truck Repairs Pty Limited (CTR)](../research/canberra-truck-repairs-pty-ltd-e0407.md) | Small to mid-size | Truck repairs and servicing | Canberra region (listing shows Queanbeyan NSW) | Low |
| [Capem Pty Limited, trading as North East Isuzu and related dealerships](../research/capem-pty-limited-t-a-north-east-isu-e0409.md) | Mid | Truck and tractor dealer group | Burton and Hampstead Gardens SA, with Port Augusta | Medium |
| [Capital Cranes and Hoists (Aust) Pty Ltd](../research/capital-cranes-hoists-aust-pty-l-e0411.md) | Small to mid | Overhead cranes and hoists | Maddington, Perth WA | Low to medium |
| [Capital Doorworks (match from the sheet's domain; legal entity unconfirmed)](../research/alice-lawrence-pty-ltd-atf-didier-fa-e0412.md) | Small to mid | Garage doors, roller shutters and gates | Hume and Mitchell, Canberra ACT | Low to medium |
| [Caps Australia Pty Ltd](../research/caps-australia-pty-ltd-e0414.md) | Small to mid-size | Compressed air, blowers and power equipment | Welshpool, WA | Low |
| [Captech Pty Ltd (Ampcontrol Captech)](../research/capacitor-technologies-pty-ltd-e0415.md) | Small to mid-size | Energy management and power electronics manufacturing | Ferntree Gully, Vic | Low |
| [Carey's Freight Lines](../research/careys-freight-lines-e1252.md) | Mid | Heavy transport and freight | Taminda (Tamworth) NSW | Low |
| [Casey's Battery Centre (Cairns), link to CTI Batteries unconfirmed](../research/casey-s-battery-centres-pty-ltd-e0525.md) | Small | Wholesale batteries | Cairns and Far North Queensland | Low |
| [Castle Chemical Pty Ltd](../research/castle-chemicals-pty-ltd-e0423.md) | Small to mid | Chemical manufacturing | Sandgate and Newcastle West, NSW | Low to medium |
| [Cava Hydraulics and Engineering](../research/cava-hydraulics-engineering-e0424.md) | Mid | Hydraulics, engineering and scaffold services for mining | Mount Isa QLD, with Brisbane and Townsville | Low to medium |
| [Ceejay Engineering (Ceejay Precision Engineering)](../research/ceejay-precision-engineering-e0435.md) | Small to mid | Precision machining and fabrication | Welshpool WA | Low |
| [Central Highlands Tools](../research/central-highlands-tools-e0452.md) | Small | Tool supplier | Emerald QLD | Low |
| [Central West Diesel](../research/central-west-diesel-pty-ltd-e0438.md) | Small | Diesel repair & parts | Forbes, NSW | Low |
| [Charmans (Charmans Australia)](../research/charmans-spray-powder-equipment-e1257.md) | Small to mid | Spray, powder coating and fluid handling equipment | Adelaide SA | Low |
| [Chemetall (Australasia) Pty Ltd](../research/chemetall-australasia-pty-ltd-e0449.md) | Mid | Surface treatment chemicals and aerospace products | Bayswater North VIC | Medium |
| [Chess Engineering Pty Ltd (Chess Industries group)](../research/chess-engineering-pty-ltd-nsw-e0451.md) | Mid | Fabrication and engineering | Sydney NSW | Medium |
| [Circular Solutions (listed on Close the Loop's contacts page)](../research/circular-solutions-pty-ltd-e0039.md) | Mid | Resource recovery and recycling | Reservoir VIC | Low |
| [Civcon Water Services](../research/civcon-water-services-pty-ltd-e0455.md) | Small | Septic systems, tanks and pumps | Heatherbrae NSW | Low |
| [Clamp Electrical Industries Pty Ltd](../research/clamp-electrical-industries-pty-ltd-e0457.md) | Small | Electric motor repair and rewinding | Port Melbourne VIC | Low |
| [Clayton's Towing Service](../research/clayton-s-towing-service-pty-ltd-e0461.md) | Mid | Towing and heavy vehicle recovery | Nambour QLD, with depots from the Gold Coast to Mackay | Low to medium |
| [Clean Oil Services Pty Ltd (formerly Oil Solutions N.Q.)](../research/clean-oil-services-pty-ltd-t-a-oil-s-e1262.md) | Small | Oil analysis, filtration and lubrication | Garbutt (Townsville) QLD | Medium |
| [Coal Mines Insurance Pty Ltd (CMI), subsidiary of Coal Services Pty Limited](../research/coal-mines-insurance-pty-ltd-e0469.md) | Mid-size | Workers compensation insurance (NSW coal industry) | New South Wales | Good |
| [Codemo Machinery Services Pty Ltd](../research/codemo-machinery-services-e1264.md) | Small | Agricultural machinery dealer | Griffith NSW | Good |
| [ComAp Pty Ltd](../research/comap-pty-ltd-e0476.md) | Small to mid-size | Generator and power control systems | Adelaide SA per one source (other sources say Perth WA or Yarraville VIC) | Medium |
| [Comlek Group Pty Ltd](../research/comlek-group-pty-ltd-e0044.md) | Mid | Electrical, HVAC and plumbing contractor | Mackay Harbour QLD | Medium |
| [Comtel (comtel.com.au); legal entity not confirmed](../research/comtel-pty-ltd-e0483.md) | Small | Telecommunications, SIP trunking and radio networks | Queensland (Brisbane branch, directory lists Toowoomba) | Medium |
| [Containit Solutions](../research/containit-solutions-e0489.md) | Mid | Industrial storage and spill containment equipment | Australia (sells nationwide) | Medium |
| [Conveyor Logistics](../research/conveyor-logistics-pty-ltd-e0492.md) | Small | Material handling and warehouse automation | Epping VIC | Low |
| [Cool Breeze Rentals (legal entity is a unit trust)](../research/cool-breeze-rentals-pty-ltd-e0493.md) | Mid | Temporary cooling and heating hire | National (Melbourne, Sydney, Brisbane, Adelaide, Perth, Newcastle, plus NZ) | Good |
| [Cooper Fluid Systems](../research/cooper-fluid-systems-e0447.md) | Mid | Hydraulics, pneumatics and fluid handling | Branches in QLD, NSW, VIC, WA and TAS | Medium |
| [Corporate Flag and Banner Co Pty Ltd](../research/corporate-flag-banner-co-pty-ltd-e0442.md) | Small | Flags and banners | Bayswater VIC | Low |
| [Cotter Builders](../research/cotter-builders-pty-ltd-e0505.md) | Small | Residential and commercial building | Mackay and Whitsundays QLD | Low to medium |
| [Coxons Group Australia](../research/coxons-group-australia-e0506.md) | Small to mid | Cooling equipment maintenance and supply | Location unconfirmed | Low |
| [Crane Logistics Pty Ltd](../research/crane-logistics-pty-ltd-e0511.md) | Small | Crane hire | Paget (Mackay) QLD | Low |
| [Cranetec (match to Starlluf unconfirmed)](../research/starlluf-cranes-pty-ltd-e0513.md) | Small | Crane sales, rental and maintenance | Smithfield NSW (pages also mention Melbourne) | Low |
| [CreditorWatch Pty Ltd](../research/creditorwatch-pty-ltd-e2033.md) | Mid | Commercial credit reporting | Sydney NSW | Medium |
| [Crib Point Engineering Pty Ltd](../research/crib-point-engineering-pty-ltd-e0508.md) | Small | Engineering & fabrication | Crib Point, Victoria | Low |
| [Critical Diesel Services (a division of The Critical Group)](../research/critical-diesel-services-e0517.md) | Small | Diesel and generator repairs | Erskine Park NSW | Low |
| [Crokers Fuel & Oils Pty Ltd](../research/crokers-fuel-oils-pty-ltd-e0518.md) | Small to mid-size | Fuel and lubricants distribution | Paget (Mackay), QLD | Medium |
| [Crokers Truck Centre](../research/croker-truck-centre-e0519.md) | Small to mid-size | Truck dealership and service | Mackay, QLD | Medium |
| [Crommelins (The Crommelin Group)](../research/crommelin-air-and-power-pty-ltd-t-as-e0178.md) | Mid | Generators and compressed air equipment | Australia (city not confirmed) | Low |
| [Crossy's Crane Hire](../research/crossy-s-crane-hire-e0521.md) | Small | Crane hire and heavy lifting | Cairns, Queensland | Low |
| [Cummins & Noonan Electrical](../research/cummins-noonan-electrical-pty-ltd-e0528.md) | Small | Electrical contracting | Mildura VIC | Low |
| [Curtin Engine Reconditioning](../research/curtin-engine-reconditioning-pty-ltd-e1276.md) | Small | Engine machining and reconditioning | Paget (Mackay) QLD | Low to medium |
| [Customer First Contracting](../research/customer-first-contracting-e0530.md) | Small | Contracting and building services | Newman WA (per one listing) | Low |
| [DGL AUSblue Pty Ltd](../research/ausblue-pty-ltd-e0049.md) | Mid | AdBlue (diesel exhaust fluid) manufacture | Brisbane QLD (earlier reports: WA) | Medium |
| [DMK Engineering Pty Ltd](../research/dmk-engineering-e0595.md) | Mid | Engineering and fabrication | Mount Gambier SA | Medium |
| [DOC Trucks](../research/doc-trucks-pty-ltd-e0597.md) | Small | Truck sales, hire and finance | Baranduda VIC | Low |
| [DRWA Building Doors (entity link unconfirmed)](../research/vdc-pty-ltd-t-a-drwa-building-doors-e0605.md) | Small | Roller doors, installation and repairs | Yangebup WA | Low |
| [Daimler Trucks Adelaide (Velocity Truck Centres)](../research/daimler-truck-adelaide-e0536.md) | Mid | Truck dealership | Regency Park SA | Medium |
| [Daimler Trucks Laverton (Velocity Truck Centres)](../research/daimler-truck-laverton-e0607.md) | Mid | Truck dealership | Truganina (Melbourne) VIC | Medium |
| [Daimler Trucks Perth (Velocity Truck Centres)](../research/daimler-trucks-perth-e0537.md) | Mid | Truck dealership | Hazelmere WA (also Broome) | Medium |
| [Dananni Haulage](../research/dananni-haulage-e1280.md) | Small | Hotshot freight and heavy haulage | Perth WA | Medium |
| [Darren O'Brien Plumbing & Roofing](../research/darren-o-brien-plumbing-pty-ltd-e1282.md) | Small | Plumbing and roofing | New South Wales | Low |
| [Davison Earthmovers](../research/davison-earthmoving-e0546.md) | Mid | Earthmoving and civil contracting | Royal Park SA | Medium |
| [De.mem Limited (with Stevco Seals & Pumps Victoria)](../research/de-mem-stevco-pty-ltd-e0048.md) | Mid | Water and wastewater treatment | Perth WA; manufacturing at Caboolture QLD | Medium |
| [Delron Cleaning (now part of Ventia)](../research/redframe-p-l-t-a-delron-cleaning-e0561.md) | Mid | Commercial cleaning and maintenance | Western Australia | Medium |
| [Denco Diesel & Turbo](../research/denco-diesel-turbo-e1290.md) | Small to mid-size | Turbochargers and diesel fuel injection parts | Australia (head office not stated in results) | Medium |
| [Denton Engineering Group](../research/denton-engineering-and-hydraulics-pt-e0566.md) | Small | Engineering workshop and hydraulics | Thornton (Newcastle) NSW | Low |
| [Dexion (Australia) Pty Ltd](../research/dexion-australia-pty-ltd-e0575.md) | Mid-size | Storage and materials-handling systems | Seven Hills, NSW | Medium |
| [Diesel Parts & Service Pty Ltd](../research/diesel-parts-service-pty-ltd-e0584.md) | Small to mid-size | Diesel engines, parts and service | Hamilton, Brisbane QLD | Medium |
| [Dimet Tools](../research/dimet-tools-e0589.md) | Small | Tool and industrial supplies | Berrimah NT | Low |
| [Direct Couriers (Perth branch)](../research/direct-couriers-perth-pty-ltd-e1674.md) | Mid | Same-day courier | Perth WA | Medium |
| [Dixon Commercial Real Estate (formerly L.J. Colquhoun Dixon Commercial Real Estate)](../research/dixon-commercial-real-estate-pty-ltd-e0593.md) | Small | Commercial real estate agency | Albury NSW | Medium |
| [Drac Mechanical Pty Ltd](../research/drac-mechanical-pty-ltd-e0601.md) | Mid | Generator enclosures and power systems | Pakenham VIC (also Traralgon) | Medium |
| [Driveline Services Australia Pty Ltd](../research/driveline-services-australia-e0602.md) | Mid-size | Automotive aftermarket driveline parts and services | Acacia Ridge, Queensland | Medium |
| [Dullys Customs & Engineering](../research/dullys-customs-engineering-pty-ltd-e0955.md) | Small | Engine reconditioning and machining | Bundamba (Ipswich) QLD | Low |
| [Dunn's Twin City Cranes Pty Ltd](../research/dunn-s-twin-city-cranes-pty-ltd-e0606.md) | Small | Crane hire and access equipment | Wodonga VIC (also Corowa NSW) | Medium |
| [Dynamic Fire Pty Ltd](../research/dynamic-fire-pty-ltd-e0613.md) | Small | Fire protection services | Tamworth NSW | Low |
| [ESS Electrical Supply Solutions](../research/electrical-supply-solutions-e0638.md) | Small | Electrical supplies | Berrimah NT | Low |
| [Ebsray Pumps Pty Limited](../research/ebs-ray-pumps-pty-ltd-e1721.md) | Mid-size | Pump manufacturing | Cromer, Sydney NSW | Good |
| [Electrical Testing Services Pty Ltd (ETS)](../research/electrical-testing-services-pt-l-aud-e0053.md) | Small to mid-size | Electrical, fire and biomedical compliance testing | NSW (Castle Hill / Baulkham Hills) | Medium |
| [Elite Electrical Controls](../research/elite-electrical-controls-pty-ltd-e0637.md) | Small | Switchboards and control panels | Capalaba QLD | Low |
| [Emerald Office Supplies](../research/emerald-office-supplies-e0648.md) | Small | Office supplies retailer | Emerald QLD | Low |
| [Energy Aware Pty Ltd](../research/energy-aware-pty-ltd-e0658.md) | Small | Commercial solar and batteries | Caulfield North (Melbourne) VIC | Medium |
| [Engine Australia](../research/engine-australia-e0662.md) | Small to mid-size | Aftermarket diesel engine parts | Australia (location not stated in results) | Low |
| [Engine Engineering (NT)](../research/engine-engineering-service-nt-pty-e0665.md) | Small | Engine and vehicle engineering | East Arm (Darwin) NT | Low |
| [Engine Protection Equipment Pty Ltd (EPE)](../research/engine-protection-equipment-pty-ltd-e0674.md) | Small to mid-size | Engine systems & filtration supply/fabrication | Bibra Lake WA | Good |
| [Engineering Mining and Petroleum (EMP)](../research/engineering-mining-petroleum-pty-l-e0652.md) | Small | Fuel infrastructure and petroleum services | Tamworth NSW | Medium |
| [Engineering Unlimited Pty Ltd](../research/engineering-unlimited-e0664.md) | Small | Fabrication and machining | Taminda (Tamworth) NSW | Low |
| [Enirgi Power Storage Pty Ltd (formerly Alco Battery Sales (Aust) Pty Limited)](../research/alco-battery-sales-aust-pty-ltd-e0666.md) | Mid-size | Battery importing and distribution | NSW (began in Sydney); branches listed in Orange NSW and Toowoomba QLD | Medium |
| [Enwise Electrical Pty Ltd](../research/enwise-electrical-pty-ltd-e0671.md) | Small to mid-size | Electrical, refrigeration and solar | Emerald, Queensland | Medium |
| [Fast Fire Protection Pty Ltd](../research/f-a-s-t-fire-protection-pty-ltd-e0709.md) | Small | Fire safety equipment and services | Muswellbrook NSW | Low |
| [Ferguson's Diesel Services](../research/ferguson-diesel-service-pty-ltd-e0714.md) | Small | Diesel servicing and truck parts | Mount Gambier SA | Low |
| [Fire & Safety Industries Pty Ltd](../research/fire-safety-industries-pty-ltd-e0719.md) | Small | Fire protection and safety services | Mansfield (Brisbane) QLD | Low |
| [FireShield Services](../research/fireshield-fire-services-pty-ltd-e0720.md) | Small | Fire systems and electrical contracting | Joondalup WA | Low |
| [Fleurieu Cranes Pty Ltd](../research/fleurieu-cranes-pty-ltd-e0730.md) | Mid | Crane hire | Wingfield (Adelaide) SA | Medium |
| [Fleurieu Security Systems](../research/fleurieu-security-systems-e0731.md) | Small | Security systems installation and service | Victor Harbor, SA | Low |
| [Followmont Transport](../research/followmont-transport.md) | Large | Transport & trucks | Brisbane QLD | Good |
| [Form 1 Fire Protection Pty Limited](../research/form-1-fire-protection-pty-limited-a-e0743.md) | Mid | Fire safety services | Sydney NSW (also ACT) | Medium |
| [Fraedom Pty Ltd (formerly Spendvision, earlier Circum Solutions)](../research/fraedom-pty-ltd-e1899.md) | Mid-size | Expense and payment management software (SaaS) | Australian entity; group headquarters listed as London, UK | Medium |
| [Freo Group Pty Ltd (formerly Freo Machinery)](../research/freo-machinery-e0752.md) | Mid-size | Crane hire & heavy lifting | Western Australia (Bibra Lake / Collie listings) | Medium |
| [Fuel Doctors Australia Pty Ltd](../research/fuel-doctors-australia-pty-ltd-e0758.md) | Small | Fuel tank cleaning and fuel additives | Oxley (Brisbane) QLD | Low |
| [G-Solar & Electrical](../research/g-solar-electrical-e0761.md) | Small | Solar and electrical services | Stratford (Cairns) QLD | Medium |
| [G.P. Embelton & Company Pty Ltd](../research/gp-embelton-and-co-pty-ltd-qld-e0642.md) | Mid | Timber flooring and noise and vibration control | Coburg North VIC | Low |
| [GBP Cranes and Heavy Haulage (Gunnedah Building Products)](../research/gunnedah-building-products-pty-ltd-t-e0769.md) | Mid | Crane hire and heavy haulage | Gunnedah NSW (also Narrabri and Tamworth) | Medium |
| [Genelite Pty Ltd](../research/genelite-pty-ltd-e0055.md) | Mid | Generator sets | Salisbury (Brisbane) QLD | Medium |
| [Geraldton Cranes](../research/geraldton-cranes-pty-ltd-e0056.md) | Small | Crane hire / lifting | Geraldton, WA | Low |
| [Geraldton Towing Services](../research/geraldton-towing-services-e0782.md) | Small | Towing and heavy recovery | Wonthella (Geraldton) WA | Low |
| [Golding Contractors](../research/golding-contractors.md) | Mid to large | Mining & resources | Queensland | Medium |
| [Goodsell Earthmoving Pty Ltd](../research/goodsell-earthmoving-pty-ltd-e0802.md) | Small to mid-size | Earthmoving and quarry products | Townsville, Queensland | Low |
| [Graeme Spargo Transport Pty Ltd](../research/graeme-spargo-transport-e1323.md) | Mid | General freight and interstate haulage | Parwan (Bacchus Marsh) VIC | Low |
| [Grafton Air (probable match)](../research/bm-gavin-pty-ltd-t-as-grafton-air-co-e0806.md) | Small | Air conditioning and commercial refrigeration | Grafton NSW | Low |
| [Hallam Truck Centre](../research/hallam-truck-centre.md) | Mid-size | Transport & trucks | Hallam VIC | Medium |
| [Halpin Plumbing Pty Ltd](../research/halpin-plumbing-pty-ltd-e0826.md) | Small | Plumbing and drainage | Tamworth NSW | Low |
| [Harnex](../research/harnex-pty-ltd-e0835.md) | Small | Cable assemblies and wiring harnesses | Brendale, QLD | Low |
| [Hartwigs Trucks Pty Ltd](../research/hartwig-s-trucks-pty-ltd-e0837.md) | Mid-size | Truck and bus dealership | Wagga Wagga NSW | Good |
| [Heatleys (Heatley Sales Pty Ltd)](../research/heatley-sales-pty-ltd-e0846.md) | Mid-size | Safety, industrial and workwear supply | Canning Vale, Western Australia | Medium |
| [Heavy Automatics (HA Parts)](../research/ha-parts-pty-ltd-e0847.md) | Mid | Allison transmission parts and service | Sydney NSW | Low |
| [Hedland Electrical](../research/hedland-electrical-pty-ltd-e0849.md) | Small | Electrical contracting | Port Hedland WA | Low |
| [Heinemann Electric Pty Ltd t/as CBI-electric: Australia](../research/heinemann-electrical-pty-ltd-e0426.md) | Mid-size | Low-voltage electrical equipment manufacturing | Hallam, Melbourne VIC | Medium |
| [Henchman Products Pty Ltd](../research/henchman-products-pty-ltd-e0059.md) | Mid | Tool kits and tool control systems | Cardiff (Newcastle) NSW | Medium |
| [Hi Tech Diesel Injection Pty Ltd](../research/hi-tech-diesel-injection-pty-ltd-e0864.md) | Small | Diesel injection repair and supply | Kilburn (Adelaide) SA | Low |
| [Hi-Torque](../research/hi-torque-truck-spares-e0855.md) | Small | Heavy vehicle repairs and parts | Wetherill Park NSW (also Dubbo NSW) | Low |
| [High Energy Service (HES)](../research/high-energy-services-pty-ltd-e0852.md) | Mid | High voltage and electrical services | Australia | Low |
| [Hogan's Heavy Haulage](../research/hogans-heavy-haulage-pty-ltd-e0061.md) | Small to mid-size | Heavy haulage & transport | Hunter Valley, NSW | Low |
| [HoseCo Australia](../research/hoseco-australia.md) | Small to mid-size | Parts & distribution | Midvale WA | Low to medium |
| [Hydro-Chem Pty Ltd (Australian HydroChem)](../research/hydrochem-pty-ltd-e0063.md) | Small | Water treatment and industrial cleaning | Braeside VIC | Low |
| [Hydrosteer](../research/hydrosteer.md) | Small to mid-size | Parts & distribution | Bayswater and Laverton North VIC | Medium |
| [IAC Acoustics (Australia) Pty Ltd](../research/iac-acoustics-australia-pty-ltd-e0888.md) | Small | Noise control products | Sydney NSW | Medium |
| [Incite Security Pty Ltd](../research/incite-security-pty-ltd-e0903.md) | Small | Electronic security systems | Geraldton WA | Medium |
| [Industrial Plant Training Group Pty Ltd, trading as Start Training Group](../research/industrial-plant-training-group-e0096.md) | Small to mid-size | Vocational training (RTO) | Ferntree Gully, Victoria | Medium |
| [Inland Truck Centres](../research/inland-truck-centres.md) | Mid-size | Transport & trucks | Dubbo NSW (head office) | Low to medium |
| [J&P Richardson Industries (JPR)](../research/j-p-richardson-industries-pty-ltd-e0963.md) | Mid-size | Electrical and mechanical contracting and engineering | Wacol, QLD | Medium |
| [J.T. Fossey (Sales) Pty Ltd](../research/j-t-fossey-sales-pty-ltd-e0968.md) | Mid-size | Motor vehicle and truck dealership | Tamworth NSW (inferred) | Medium |
| [JD Security](../research/jd-security-pty-ltd-e0943.md) | Mid-size | Security systems integration | Brisbane QLD (one source says Wetherill Park NSW) | Medium |
| [JDN Monocrane Pty Ltd](../research/jdn-monocrane-pty-ltd-e1357.md) | Mid | Overhead crane and hoist manufacturing | Yatala QLD (sites in VIC, NSW, SA) | Medium |
| [JJ's Waste & Recycling](../research/jj-s-waste-recycling.md) | Mid-size | Services & facilities | Brisbane QLD and Victoria | Medium |
| [Jenkin Bros Engineers (Australia) Pty Ltd](../research/jenkin-bros-engineers-aust-p-l-ce-e0945.md) | Mid-size | Engineering and fabrication | Melbourne outer east, VIC | Medium |
| [Jenkin Bros Engineers (Australia) Pty Ltd, trading as Jenera](../research/jenkin-bros-engineers-aust-p-l-e0944.md) | Small to mid-size | Metal fabrication and engineering | Bayswater, Victoria (Melbourne) | Good |
| [John Papas Trailers](../research/john-papas-trailers-aust-pty-ltd-e1654.md) | Small to mid-size | Trailer manufacturing and sales | Welshpool, WA | Medium |
| [John Quinn Radiators Pty Ltd](../research/john-quinn-radiator-repairs-e1361.md) | Small | Radiator repairs | Not confirmed | Low |
| [John West Logistics Pty Ltd](../research/john-west-logistics-pty-ltd-e0959.md) | Mid | Contract logistics and fleet | Clontarf (Brisbane) QLD | Medium |
| [Johnston's Transport (Smithfield NSW)](../research/johnston-s-transport-industries-p-l-e1362.md) | Small | Waterfront and general haulage | Smithfield (Sydney) NSW | Low |
| [Jolly Good Auto Electrics](../research/jolly-good-auto-electrics-pty-ltd-e0961.md) | Small | Auto electrical and air conditioning | Karratha WA | Low |
| [Just Fuel Petroleum Services Pty Ltd](../research/just-fuel-petroleum-services-pty-ltd-e0974.md) | Small | Specialist and racing fuels | Australia | Medium |
| [K&R Hydraulics](../research/k-r-hydraulics-e1367.md) | Small | Hydraulic repair, sales and hire | Thornton (Newcastle) NSW | Low |
| [KSG Civil and Construction Pty Ltd](../research/ksg-civil-and-construction-pty-ltd-e0066.md) | Small | Civil and building construction | Mackay QLD | Low |
| [Karratha Contracting Pty Ltd](../research/karratha-contracting-pty-ltd-e0983.md) | Small | Trades and building contracting | Karratha WA | Low |
| [Kempe Engineering Pty Ltd, trading as AP Kempe Engineering (match from the mail domain)](../research/ap-engineering-pty-ltd-e0989.md) | Mid | Industrial engineering and fabrication | Geelong VIC head office; also Tasmania and the Pilbara | Low to medium |
| [Knight's Heavy Towing](../research/knight-s-towing-pty-ltd-e1003.md) | Small | Heavy vehicle towing | Springwood (Brisbane) QLD | Low |
| [Knox Engineering Pty Ltd](../research/knox-engineering-pty-ltd-e1005.md) | Small | Metal fabrication | Ingleburn (Sydney) NSW | Low |
| [Kraus & Naimer Pty Ltd](../research/kraus-naimer-pty-ltd-e1013.md) | Mid | Electrical switchgear | Ashfield NSW | Medium |
| [Krneta Building Surveyors](../research/krneta-building-surveyors-pty-ltd-e1015.md) | Mid | Building surveying and certification | Cremorne (Melbourne) VIC | Low |
| [L. & M. Radiator Pty Ltd (Mesabi)](../research/l-m-radiator-pty-ltd-e1373.md) | Mid | Cooling and heat transfer products | Welshpool (Perth) WA | Medium |
| [LAI Switchboards Australia (LAI Industries Pty Ltd)](../research/lai-switchboards-australia-pty-ltd-e1022.md) | Mid | Switchboard manufacturing | Adelaide SA (sites in QLD, VIC, NSW) | Medium |
| [LINKfire Pty Ltd](../research/linkfire-pty-ltd-e1041.md) | Mid | Fire safety and compliance services | Melbourne VIC | Low |
| [Lacnam Paints Australia](../research/lacnam-paints-australia-e1021.md) | Small | Industrial coatings and paint manufacturing | Girraween NSW | Low |
| [Laser Electrical Swan Hill (formerly Elliott's Electrical)](../research/elliott-s-electrical-e1026.md) | Small to mid-size | Electrical contracting | Swan Hill, Vic | Medium |
| [Lismore Diesel Centre](../research/lismore-diesel-services-pty-ltd-e1381.md) | Small | Diesel injection repair and parts | South Lismore NSW | Low |
| [Loughlin Crane Hire](../research/loughlin-crane-hire-e1055.md) | Small | Crane hire | Toowoomba QLD | Low |
| [M & S Transport](../research/m-s-transport-service-pty-ltd-e1167.md) | Small | Trucking and freight forwarding | Ringwood (Melbourne) VIC | Low |
| [MHS Group (Mobile Hose Solutions)](../research/mobile-hose-solutions-pty-ltd-t-as-e1138.md) | Mid | Hydraulic and industrial hose | Melbourne VIC (sales in Adelaide and Sydney) | Low |
| [MRAEL Limited](../research/mrael-limited-e1162.md) | Mid-size | Apprenticeship employment & training | Mackay, QLD | Medium |
| [MTQ Engine Systems](../research/mtq-engine-systems.md) | Mid-size | Parts & distribution | Australia-wide (head office Victoria) | Medium |
| [Mackay City Auto Group Pty Ltd](../research/mackay-city-auto-group-t-a-mackay-ci-e1062.md) | Small | Multi-franchise car dealership | Mackay QLD | Medium |
| [Mackay Truck Parts & Repairs](../research/mackay-truck-parts-service-e1064.md) | Small | Truck parts and repairs | Paget (Mackay) QLD | Medium |
| [Mammoth Equipment & Exhausts (MEI Group)](../research/mammoth-equipment-exhausts-e0068.md) | Mid-size | Engineered exhausts and thermal covers for heavy equipment | Canning Vale, Perth, WA | Medium |
| [Maney Transport Pty Ltd](../research/maney-transport-pty-ltd-e1084.md) | Mid | Line-haul freight | Meadowbrook (Brisbane) QLD | Low |
| [Mangelsdorf Engineering Pty Ltd](../research/mangelsdorf-engineering-pty-ltd-e1085.md) | Small | Mining equipment machining and rock drill rebuilds | Perth and Kalgoorlie WA | Low |
| [Marshall Engineering Pty Ltd](../research/marshall-engineering-pty-ltd-e1091.md) | Small | Engineering services | Maddingley (Bacchus Marsh) VIC | Low |
| [Mavin Truck Centre Pty Limited](../research/mavin-truck-centre-pty-ltd-e1100.md) | Small | Truck dealership | South Kempsey NSW | Medium |
| [McCarthy Plumbing Group (formerly David McCarthy Plumbing)](../research/mccarthy-plumbing-group-e0070.md) | Small | Plumbing and gas fitting | Laverton North, Victoria | Medium |
| [McMahons Waste Removal](../research/mcmahons-waste-removal-pty-ltd-e1111.md) | Small | Waste removal | Leeton NSW | Low |
| [Mecc Alte Alternators Pty Ltd](../research/mecc-alte-alternators-pty-ltd-e1114.md) | Small to mid-size | Alternator sales and support | Dry Creek, SA | Medium |
| [Mechanical Project Services](../research/mechanical-project-services-pty-ltd-e1115.md) | Mid | Mechanical, HVAC and solar services | Caringbah NSW per one listing (WA per another) | Low |
| [Melbourne International Truck Centre (former trading name)](../research/melbourne-international-truck-centre-e1400.md) | Mid | Truck dealership | Melbourne VIC | Low |
| [Membrey's Transport & Crane Hire](../research/membrey-s-transport-crane-hire.md) | Small to mid-size | Equipment hire & rental | Dandenong South VIC | Medium |
| [Metro Express (possible match)](../research/metro-express-vic-pty-ltd-e1130.md) | Small | On-demand and dedicated truck transport | Sunshine West VIC | Low |
| [Mick Collyer Auto Electrical and Air Conditioning](../research/mick-collyer-auto-electrical-air-c-e1104.md) | Small | Auto electrical and air conditioning | Westdale NSW | Low |
| [Mildura Truck Centre](../research/mildura-truck-centre.md) | Small to mid-size | Transport & trucks | Mildura VIC | Low to medium |
| [Milspec Manufacturing Pty Ltd](../research/milspec-manufacturing-pty-ltd-e1142.md) | Small to mid-size | Precision engineering and contract manufacturing | Albury, NSW | Good |
| [Minerals Council of Australia](../research/minerals-council-of-australia-e1144.md) | Small | Industry association (mining) | Canberra ACT | Good |
| [Mini-Tankers Australia Pty Ltd (Refuelling Solutions group)](../research/mini-tankers-australia-pty-ltd-e1763.md) | Mid-size | Mobile fuel and lubricant delivery | Australia-wide | Medium |
| [Modern Towing & Salvage (Aust) Pty Ltd](../research/modern-towing-salvage-aust-p-l-e1150.md) | Small | Heavy towing, salvage and truck repairs | Laverton North VIC | Medium |
| [Monaro Freight](../research/monaro-freight-e1887.md) | Small | Freight and haulage | Cooma NSW | Low |
| [Multi-wing Australia](../research/multi-wing-australia-e1173.md) | Small | Axial fans (industrial cooling/ventilation) | Tullamarine VIC | Low |
| [Multilec Engineering Pty Ltd](../research/multilec-engineering-pty-ltd-e1174.md) | Small | Electrical engineering and equipment refurbishment | Welshpool (Perth) WA | Low |
| [Muswellbrook Security Services](../research/muswellbrook-security-services-e1103.md) | Small | Security guards and alarm and CCTV installation | Muswellbrook NSW | Low |
| [NQ Cleaning & Paints](../research/nq-cleaning-paints-e1610.md) | Small | Cleaning products and paint supplies | Mackay QLD | Low |
| [NQ Electrical](../research/fishwebb-pty-ltd-t-a-nq-electrical-e1734.md) | Small | Electrical and solar contracting | Townsville QLD | Low |
| [National Truck Repairs Newcastle Pty Ltd](../research/national-truck-repairs-newcastle-p-l-e1615.md) | Small | Heavy vehicle accident repairs | Beresfield (Newcastle), NSW | Low |
| [Nelson Exhaust (QLD) Pty Ltd](../research/nelson-exhaust-qld-pty-ltd-e1582.md) | Small | Heavy-duty exhaust manufacture and supply | Rocklea, QLD | Medium |
| [Nelson Global Products (Australian entity not confirmed)](../research/nelson-global-products-australia-pty-e0076.md) | Mid | Exhaust and emissions products | Not confirmed | Low |
| [Nessco Pressure Systems (NPS)](../research/nessco-pressure-systems-e0077.md) | Small | Compressors and pressure systems | Western Australia | Low |
| [Network Transport Services](../research/network-transport-services.md) | Small to mid-size | Transport & trucks | Clayton VIC | Low |
| [Noordeman Diesel](../research/noordeman-diesel-pty-ltd-e1599.md) | Small | Diesel engine servicing and rebuilds | Welshpool (Perth) WA | Low |
| [Norbar Torque Tools (Australia) Pty Ltd](../research/norbar-torque-tools-pty-ltd-e1600.md) | Mid | Torque tools and calibration | Edwardstown (Adelaide) SA | Medium |
| [Norman G Clark (A/Asia) Pty Ltd](../research/norman-g-clark-pty-ltd-e1593.md) | Small | Industrial and diesel engine equipment | Heidelberg West VIC | Medium |
| [North Coast Heavy Towing Pty Ltd](../research/north-coast-heavy-towing-pty-ltd-e1577.md) | Small | Heavy towing and recovery | Northern NSW (Woolgoolga and Ballina listings) | Medium |
| [North East Region Water Corporation (North East Water)](../research/north-east-region-water-authority-e1588.md) | Mid | Water and sewerage utility | Wodonga VIC | Good |
| [North Mackay Radiators Pty Ltd (trading as MRC Australia)](../research/north-mackay-radiators-pty-ltd-e1163.md) | Small | Industrial radiator and heat transfer servicing | Mackay QLD | Medium |
| [North Star Motors](../research/north-star-motors-nsw-pty-ltd-e1605.md) | Small to mid-size | Truck dealership (Western Star) | Heatherbrae (Newcastle area) NSW | Medium |
| [Northwest Mining Company](../research/northwest-mining-auto-electrical-m-e1179.md) | Small | Mine support and auto electrical services | Muswellbrook NSW | Low |
| [Nowra Truck and Tractor Repairs Pty Limited](../research/nowra-truck-tractor-repairs-p-l-e1420.md) | Small | Truck and tractor repairs | Bomaderry (Nowra) NSW | Low |
| [O'Brien Electrical Campbellfield](../research/o-brien-electrical-campbellfield-e0052.md) | Small | Electrical contracting | Campbellfield VIC | Medium |
| [O'Neill & Brown Fire Services (ONBFS)](../research/o-neill-browne-fire-services-pty-l-e1628.md) | Small | Fire protection systems | Canberra ACT | Low |
| [On The Move Transport](../research/on-the-move-transport-pty-ltd-e1646.md) | Small | Crane truck hire and transport | Highland Park (Gold Coast) QLD | Low |
| [PETRO Industrial Pty Ltd](../research/petro-industrial-bne-pty-ltd-e0082.md) | Mid | Bulk fuel storage tanks and dispensing | Narangba QLD | Medium |
| [PR Power Pty Ltd](../research/pr-power-e0086.md) | Mid | Diesel generators and lighting towers | Yatala QLD | Low |
| [Pacific Radiator Services](../research/pacific-radiator-services-e1651.md) | Small | Radiators and cooling systems | Cairns QLD | Low |
| [Parry Logistics Pty Ltd](../research/parry-logistics-e1657.md) | Small to mid-size | Transport and logistics | Taminda, NSW | Medium |
| [Paull and Warner Resources (PWR)](../research/paull-warner-resources-pty-ltd-e1732.md) | Mid | Site-based safety and emergency services | Kewdale (Perth) WA | Low |
| [Pickering Transport Group (PTG)](../research/pickering-transport-pty-ltd-e1724.md) | Mid-size | Road freight and distribution | Victoria/NSW border region (Swan Hill, Murray Downs) | Medium |
| [Piping & Industrial Supplies Australia Pty Ltd (trading as AJp Industrial Supplies)](../research/piping-industrial-supplies-austral-e0191.md) | Small | Pipeline and industrial supplies | Australia (location not confirmed) | Low |
| [Possibly Optimum Handling Solutions (match from the sheet's mail domain only)](../research/advance-optimum-group-pty-ltd-e1640.md) | Small | Materials handling equipment | Lake Cargelligo NSW (directory listing) | Low |
| [Powertec Telecommunications Pty Ltd](../research/powertec-telecommunications-ptd-ltd-e1697.md) | Mid | Wireless distribution and systems integration | Southport (Gold Coast) QLD | Medium |
| [Prestige Automotive NT](../research/prestige-automotive-nt-p-l-e1706.md) | Small | Auto electrical and air conditioning | Yarrawonga (Darwin) NT | Low |
| [Profire (Aust) Pty Ltd](../research/profire-safety-services-pty-ltd-e1715.md) | Small | Fire alarm and essential safety systems | Brunswick VIC | Low |
| [Progress Couriers and Taxi Trucks](../research/progress-couriers-taxi-trucks-e1718.md) | Small | Courier and taxi truck services | Adelaide, SA | Low |
| [Pullella Earthmoving](../research/pullella-earthmoving-pty-ltd-e1726.md) | Mid | Earthmoving and excavation | Perth WA | Medium |
| [Pumpwest Engineering](../research/pumpwest-engineering-e1729.md) | Small | Pump servicing and sales | Kenwick (Perth) WA | Low |
| [Queensland Trucking Association (QTA)](../research/queensland-trucking-association-e1737.md) | Small | Road freight industry association | Stones Corner (Brisbane) QLD | Medium |
| [Qwest Crane Hire](../research/qwest-crane-hire-pty-ltd-e1741.md) | Mid | Crane hire | Yeppoon and Rockhampton QLD | Medium |
| [R J Shone Fabrications (possible match)](../research/mackin-metalmasters-pty-ltd-e1794.md) | Small | Metal fabrication | Drouin VIC | Low |
| [Raptor Supplies Pty Ltd](../research/raptor-supplies-pty-ltd-e1749.md) | Small | Industrial MRO online supplier | Norwood, Australia | Medium |
| [Red Dragon Crane Hire](../research/red-dragon-crane-hire-e1754.md) | Small | Crane and forklift hire | Moranbah QLD | Low |
| [Redlands Reconditioning Supplies](../research/redlands-reconditioning-supplies-p-l-e1760.md) | Small to mid-size | Engine reconditioning tools distributor | Australia (location not stated in results) | Medium |
| [Regal Transport (formerly N&L Transport)](../research/regal-transport-group-limited-t-as-n-e1765.md) | Mid-size | Transport & logistics | Western Australia (Hazelmere) | Low |
| [Renhel Manufacturing Co Pty Ltd (Renseal)](../research/renhel-mfg-co-pty-ltd-e0454.md) | Small | Seals manufacture | Dandenong VIC | Low |
| [Rivsteel Sheds](../research/rivsteel-sheds-trailers-pty-ltd-e1790.md) | Small | Sheds and trailers manufacturing | Wagga Wagga NSW | Low |
| [Robowash Pty Ltd](../research/robowash-pty-ltd-e1802.md) | Small to mid-size | Industrial parts washer manufacturing | Henderson WA | Medium |
| [Rocky's Own Transport](../research/rocky-s-own-transport-e1804.md) | Mid | General and dangerous goods freight | Rockhampton QLD | Medium |
| [Rolling Bearings Company (Tasmania) Pty Ltd](../research/rolling-bearings-company-tas-p-l-e1751.md) | Small | Bearings and power transmission supplies | Devonport, Tas | Low |
| [Ronstan International Pty Ltd](../research/ronstan-international-pty-ltd-e1806.md) | Mid | Marine and rigging hardware | Mordialloc (Melbourne) VIC | Medium |
| [Ross Transport (R & A Ross)](../research/ross-transport-r-a-ross.md) | Mid-size | Transport & trucks | Port Kembla NSW | Medium |
| [Roy Powell Security (RPS)](../research/roy-powell-security-e1808.md) | Small | Security systems and alarms | Mackay (Paget) QLD | Medium |
| [Royan Truck & Trailer Repairs (Royan Group)](../research/royan-truck-trailer-repairs-e1484.md) | Mid | Heavy vehicle accident repair | Victoria (Shepparton listed); also New Zealand | Low |
| [Royan Truck & Trailer Repairs Pty Ltd (Royans)](../research/royan-truck-trailer-repairs-e0090.md) | Mid-size | Truck and trailer accident repair | Australia-wide (NSW, VIC, QLD sites) | Medium |
| [Rycon Electrical Services (name differs from sheet)](../research/rycon-electrical-automation-e1813.md) | Small | Building automation and electrical services | Sydney NSW | Low |
| [Ryde Batteries (Wholesale) Pty Ltd](../research/ryde-batteries-wholsale-pty-ltd-e0711.md) | Small | Battery wholesale and warranty | Gladesville NSW | Low |
| [S.E. Battery Service](../research/s-e-battery-service-pty-ltd-e1487.md) | Small | Battery sales and replacement | Mount Gambier SA | Low |
| [S.M.A. Motors Pty Limited (City Hino, Suttons Motors Group)](../research/s-m-a-motors-pty-ltd-t-as-city-hino-e2149.md) | Mid | Truck dealership | Arndell Park (Sydney) NSW | Medium |
| [SCF (SCF Containers) / S.C.F Group Pty Ltd](../research/scf-group-e1838.md) | Mid-size | Shipping container hire, sales and logistics | Adelaide SA head office, national depots | Medium |
| [SOS Diesel Services](../research/sos-diesel-services-e1890.md) | Small | Diesel mechanical repairs | Townsville QLD (listing) | Low |
| [Safetytech Fire Services Pty Ltd](../research/safetytech-fire-servcies-pty-ltd-e1829.md) | Small | Fire safety and safety management | Osborne Park (Perth) WA | Low |
| [Sarina Crane Hire](../research/sarina-crane-hire-pty-ltd-e1837.md) | Small | Crane hire and heavy haulage | Sarina QLD | Low |
| [Seeley Auto Electrical Pty Ltd](../research/seeley-auto-electrical-pty-ltd-e0093.md) | Small | Auto electrical and air conditioning | Kalgoorlie WA | Low |
| [Seton Australia (Brady Corporation group)](../research/seton-australia-pty-ltd-e0013.md) | Mid-size | Workplace safety signs and labels | Greystanes NSW | Medium |
| [Shaw's Darwin Transport Pty Limited](../research/shaw-s-darwin-transport-pty-e1859.md) | Mid-size | Transport & logistics | Western Sydney NSW (depot also East Arm, Darwin NT) | Medium |
| [ShineWing Australia Pty Ltd (trades as SW Accountants & Advisors)](../research/shinewing-australia-e1865.md) | Mid | Accounting and advisory | Melbourne VIC | Medium |
| [Shorelands Pty Ltd (trades as Shorelands Heavy Haulage)](../research/shorelands-pty-ltd-e1866.md) | Small | Heavy haulage | Northern Territory | Low |
| [Sicada Fire & Safety](../research/sicada-fire-safety-pty-ltd-t-a-fir-e0095.md) | Mid | Fire protection and safety | Beresfield NSW | Medium |
| [Sinclair & Rush Pty Limited](../research/sinclair-rush-pty-limited-e1875.md) | Small to mid-size | Plastic and rubber product protection manufacturing | Riverstone, NSW | Low |
| [SkillPath Pty Ltd, trading as Australian Operator Training](../research/australian-operator-training-pty-ltd-e0235.md) | Small to mid | Vocational training for resources and industrial sectors | Emerald QLD | Good |
| [Skipper Trucks](../research/skipper-trucks-e1882.md) | Mid-size | Truck dealership (IVECO) | Welshpool, WA | Medium |
| [Smart Waste Solutions Australia](../research/smart-waste-solutions-australia-e1884.md) | Small | Waste handling and recycling machinery | Malaga (Perth) WA | Low |
| [Snagfu Pty Ltd trading as DCE Electrical](../research/snagfu-pty-ltd-t-as-dce-electrical-e1886.md) | Small | Electrical contracting | Bayswater (Perth) WA | Low |
| [South Central Trucks](../research/south-central-trucks-pty-ltd-e2102.md) | Mid-size | Truck and bus dealership | Wayville, SA | Low |
| [South East Plumbing Group Pty Ltd](../research/south-east-plumbing-group-e1851.md) | Small | Plumbing | Clayton (Melbourne) VIC | Low |
| [South West Freight](../research/south-west-freight-e1945.md) | Small | General freight and storage | Mount Gambier SA | Low |
| [Southern Truck Centre (entity unclear)](../research/southern-truck-centre-pty-ltd-e1501.md) | Small | Heavy vehicle dealer or workshop | Queanbeyan NSW (listing); a Wollongong entity also exists | Low |
| [Spray Nozzle Engineering Pty Ltd (SNE)](../research/spray-nozzle-engineering-pty-ltd-e1903.md) | Mid | Industrial spray nozzles and washdown equipment | Mentone (Melbourne) VIC | Medium |
| [Stanyer Engineering Pty Ltd](../research/stanyer-engineering-pty-ltd-e1907.md) | Small | Farm machinery and pump repairs | Katunga (Goulburn Valley) VIC | Low |
| [Statewide VIC (match to sheet unconfirmed)](../research/statewide-crane-trucks-pty-ltd-as-tr-e1844.md) | Small | Crane, rigging and dogging services | Lovely Banks (Geelong area) VIC | Low |
| [Stemar Electrical Products Pty Ltd](../research/stemar-electrical-products-e1915.md) | Small to mid-size | Transformer manufacturing | Revesby NSW | Medium |
| [Swan Fabricators (WA) Pty Ltd](../research/swan-fabricators-wa-pty-ltd-e1940.md) | Small | Steel fabrication and supplies | Bibra Lake and Kewdale WA | Low |
| [T W Woods](../research/t-w-woods-construction-pty-ltd-e2062.md) | Small | Materials-handling equipment and heavy engineering | Tomago NSW | Low |
| [TORGAS](../research/torgas-inc-e2014.md) | Mid | Apprentice and trainee employment | Townsville QLD | Medium |
| [TRI Plumbing Services Pty Ltd (formerly Townson Plumbing)](../research/tri-plumbing-e2039.md) | Mid | Plumbing and gas fitting | Brisbane, Gold Coast and Mackay QLD | Low |
| [Tamex Transport](../research/tamex-transport-pty-ltd-e1958.md) | Small to mid-size | Freight and express transport | Tamworth NSW | Medium |
| [Tamworth Broadcast Services (88.9FM, 2YOU)](../research/tamworth-broadcast-services-e0113.md) | Small | Community radio | Tamworth NSW | Good |
| [Tasmanian Freight Services Pty Ltd (Tasfreight)](../research/tasmanian-freight-service-e1964.md) | Mid-size | Freight and logistics | Devonport, TAS | Medium |
| [Tatiara Truck & Trailers](../research/tatiara-truck-trailers-pty-ltd-e2056.md) | Small to mid-size | Truck and trailer repairs, servicing and parts | Bordertown, South Australia | Good |
| [Teterin Engineering](../research/teterin-engineering-co-pty-limited-e0100.md) | Small to mid-size | Engine reconditioning and machining | Islington, NSW | Medium |
| [The Pilbara Clean Machines (TPCM)](../research/the-pilbara-clean-machines-pty-ltd-e1839.md) | Mid | High-pressure cleaning and field maintenance | Tom Price WA | Medium |
| [The Truck Factory](../research/the-truck-factory-pty-ltd-e2001.md) | Small | Heavy vehicle towing, recovery and repair | Burton (Adelaide) SA | Low |
| [Toowoomba Truck Spares (TTS)](../research/toowoomba-truck-spares-e2054.md) | Small | Heavy truck and trailer parts | Toowoomba QLD | Medium |
| [Total Fire Solutions (Aust) Pty Ltd](../research/total-fire-solutions-e2019.md) | Mid | Fire protection for mining and heavy industry | Hunter Valley NSW, with a Queensland site | Medium |
| [Total Generators](../research/total-rentals-p-l-t-a-total-generato-e2020.md) | Mid | Generator supply and hire | Cloncurry, Meadowbrook and Moranbah QLD | Low |
| [Transport Women Australia Limited (TWAL)](../research/transport-women-australia-limited-e2031.md) | Small | Industry association for women in transport | National (Victoria links) | Medium |
| [Treadwell Tyres (match by name; domain differs)](../research/treadwell-tyre-services-e2032.md) | Small | Tyre sales and fitting | Paget (Mackay) QLD | Low |
| [TriCab (Australia) Pty Ltd, formerly Triangle Cables (Aust) Pty Ltd](../research/triangle-cables-aust-pty-ltd-e2035.md) | Mid-size | Cable manufacturing | Port Melbourne, VIC | Good |
| [Truck Industry Council (TIC)](../research/truck-industry-council-e2044.md) | Small | Industry association | Mermaid Waters QLD | Good |
| [Truckworks Australia (registered entity: Tasmanian Transport Repairs Pty Ltd)](../research/truckworks-australia-e1535.md) | Small | Heavy vehicle parts, rebuilds and custom Peterbilt trucks | Adelaide SA | Low |
| [Truis Pty Ltd](../research/truis-pty-ltd-e2053.md) | Mid | IT solutions and managed services | Seventeen Mile Rocks (Brisbane) QLD | Medium |
| [Ultimate Engineering + Maintenance Services (UEMS)](../research/ultimate-engineering-maintenance-s-e2064.md) | Mid | Fabrication, mobile plant maintenance and field service | Western Australia (a steel directory lists South Australia) | Low |
| [Universal Coatings WA (domain match; legal name unconfirmed)](../research/universal-trading-corporation-e2072.md) | Small | Spray painting, sandblasting and powder coating | Wangara WA | Low |
| [Universal Truck Wreckers (UTW)](../research/universal-truck-wreckers-e1540.md) | Small | Truck dismantling and used parts | Shepparton VIC | Low |
| [Vanguard Logistics Services (Aust) Pty Ltd](../research/vanguard-logistics-services-pty-ltd-e1543.md) | Mid | Customs brokerage and freight cartage | Botany NSW (also Melbourne area) | Medium |
| [Verdex Equipment Pty Ltd](../research/verdex-equipment-pty-ltd-e0102.md) | Mid | Workplace and material handling equipment | North Parramatta NSW (postal) | Good |
| [Verdons Transport (link to sheet domain unconfirmed)](../research/verdons-transport-e2087.md) | Small | Bulk and pipe haulage | New South Wales (Illawarra and Newcastle) | Low |
| [Vexa Engineering Pty Ltd (probable trading name)](../research/mmb-engineering-pty-ltd-trading-as-v-e2089.md) | Small | Water management engineering | Not confirmed | Low |
| [Viking Diesel and Electrics (current status unclear)](../research/viking-diesel-electrics-pty-limite-e1544.md) | Small | Power generation, maintenance and spare parts | Warriewood NSW | Low |
| [Voltex Power Engineers](../research/voltex-power-engineers-pty-ltd-e2101.md) | Mid | High-voltage power systems engineering | Australia | Medium |
| [WA Professional Electrical](../research/wa-professional-electrical-pty-ltd-e2119.md) | Small | Electrical contracting | Pearsall (Perth) WA | Low |
| [WA Universal Rigging and Cranes (name match; domain unconfirmed)](../research/wa-universal-crane-hire-pty-ltd-e2073.md) | Mid | Crane hire and rigging | Western Australia | Low |
| [WMT Transport](../research/wmt-transport-pty-ltd-e0422.md) | Small | Flat-top, oversize and general freight haulage | Queensland (Bowen Basin work) | Low |
| [Wagga Motors Pty Limited](../research/wagga-motors-pty-ltd-e2110.md) | Mid-size | Motor dealership (cars and trucks) | Wagga Wagga, NSW | Medium |
| [Wagga Truck Towing (Cool's Wagga Truck Towing)](../research/wagga-truck-towing-pty-ltd-e2111.md) | Small | Heavy vehicle towing and recovery | Wagga Wagga NSW | Low |
| [Wallan Engineering](../research/wallan-engineering-pty-ltd-e2117.md) | Small | Metal fabrication and engineering | Campbellfield VIC | Low |
| [Wards Transport (match by name; domain unconfirmed)](../research/wards-transport-e2121.md) | Small | Trucking and warehousing | Roma QLD | Low |
| [Waugh's Industrial Supplies](../research/waughs-industrail-supplies-pty-ltd-e2133.md) | Small | Industrial supplies | Bayswater and Bendigo VIC | Low |
| [Weld East Fabricators](../research/weld-east-fabrication-e2142.md) | Small | Contract steel, stainless and aluminium fabrication | Hazelmere (Perth) WA | Medium |
| [West Crane Services (West Cranes)](../research/west-crane-services-pty-ltd-e2146.md) | Mid | Overhead gantry crane manufacture, installation, inspection and repair | Laverton and Dandenong South VIC | Medium |
| [Westco Trucks / Westco Truck Kobelco](../research/westco-truck-sales-qld-e2145.md) | Small to mid-size | Truck dealership | Rockhampton / central Queensland | Low |
| [Western Environmental](../research/western-environmental.md) | Small to mid-size | Services & facilities | Victoria | Low |
| [Western Plains Automotive (match by name; unconfirmed)](../research/western-plains-motors-pty-ltd-e2148.md) | Mid | Car dealership | Dubbo NSW | Low |
| [Wheelie Waste Pty Ltd](../research/wheelie-waste-pty-ltd-e2155.md) | Small | Waste collection | Allansford VIC | Low |
| [Whitehorse Truck Centre](../research/whitehorse-truck-centre-e2157.md) | Small | Truck dealer and workshop | Dandenong South VIC | Medium |
| [Whitsunday Diesel & Marine](../research/whitsunday-diesel-marine-e0069.md) | Small | Marine and diesel repairs | Airlie Beach QLD | Low |
| [Williams Equipment Engineering](../research/williams-equipment-engineering-e2162.md) | Small | Plant modification and fabrication | Toowoomba QLD | Low |
| [Workbench Warehouse (match from the sheet's domain; legal entity unconfirmed)](../research/abbott-engineering-aust-pty-ltd-e2172.md) | Small | Workbench and workstation manufacturing | Braeside VIC | Low |
| [Yamaha City (match to Turnkey Powersports unconfirmed)](../research/turnkey-powersports-pty-ltd-t-a-yama-e2186.md) | Small | Motorcycle and powersports dealer | Victoria | Low |
| [Your Security Company Pty Ltd (Adelaide Home Control)](../research/your-security-company-p-l-ta-adelaid-e0149.md) | Small | Security and home automation installation | Adelaide SA | Low |
| [Zip Heaters (Aust) Pty Ltd (Zip Water)](../research/zip-heaters-aust-pty-ltd-e2193.md) | Mid | Instant boiling and chilled water systems | Condell Park NSW | Good |
| [Zoom Hydraulics](../research/zoom-hydraulics-e2194.md) | Small | Hydraulic components, design, repair and maintenance | Harristown (Toowoomba) QLD | Low |

Recurring themes in the opportunity notes (count of mentions):

| Theme | Mentions |
|---|---:|
| Tracking (parts, jobs, deliveries) | 234 |
| Scheduling and job status | 124 |
| Quoting and ordering | 56 |
| Compliance and maintenance records | 44 |
| Duplicate or merged vendor records | 8 |
| Remittance contact per group | 2 |
- Contact kinds come from rules on the email text. No address was tested or contacted.
- Record classes come from ID prefixes. `OF` as one-off is an inference.
- Fundamentals combine company pages, IBISWorld and similar profiles. Figures from different years should not be added together without care.
- This is business analysis for payment and master-data work. It is not investment advice.
