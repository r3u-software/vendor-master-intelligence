#!/usr/bin/env python3
"""Rebuild the profiled-company table, the research backlog and analysis/REPORT.md.

Run after adding or editing files in research/ (and after scripts/analyze.py).
    python scripts/build_report.py
Standard library only.
"""
import re, csv, json, pathlib, statistics as st, collections as C

ROOT = pathlib.Path(__file__).resolve().parent.parent

def parse(path):
    t = path.read_text(encoding='utf-8')
    m = re.match(r'---\n(.*?)\n---\n(.*)', t, re.S)
    meta = {}
    for line in m.group(1).split('\n'):
        k, _, v = line.partition(':'); meta[k.strip()] = v.strip()
    meta['size_band'] = meta.get('size_band', '')
    meta['rows'] = [int(x) for x in re.findall(r'\d+', meta.get('rows', ''))]
    meta['body'] = m.group(2)
    return meta

def bucket(o):
    o = o.lower()
    if o.startswith('listed'): return 'Listed company'
    if 'listed australian' in o: return 'Subsidiary of a listed Australian group'
    if o.startswith('subsidiary') or o.startswith('affiliate'): return 'Foreign-owned subsidiary or affiliate'
    if o.startswith('franchise'): return 'Franchise network'
    if o.startswith('private'): return 'Private (family or Australian)'
    if 'owned' in o and ('state' in o or 'government' in o): return 'Government-owned'
    return 'Unclear or regional group'

def num(x):
    try: return float(x)
    except ValueError: return None

def pct(a, b): return f'{a / b * 100:.1f}%' if b else '0%'

def main():
    S = json.loads((ROOT / 'analysis/stats.json').read_text())
    profiles = [parse(p) for p in sorted((ROOT / 'research').glob('*.md'))]
    ents = list(csv.DictReader(open(ROOT / 'data/entities.csv', encoding='utf-8')))
    prof_rows = {r for p in profiles for r in p['rows']}
    cols = ['slug', 'name', 'tier', 'size_band', 'sector', 'hq', 'ownership', 'ownership_bucket', 'parent', 'listed', 'employees', 'revenue_aud_m', 'metric_note', 'confidence', 'source_rows']
    with open(ROOT / 'data/profiled_companies.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(cols)
        for p in profiles:
            w.writerow([p['slug'], p['name'], p.get('tier') or 'large', p.get('size_band', ''), p['sector'], p['hq'], p['ownership'], bucket(p['ownership']), p['parent'], p['listed'], p['employees'], p['revenue_aud_m'], p['metric_note'], p['confidence'], ' '.join(map(str, p['rows']))])
    # backlog
    nf_path = ROOT / 'data/research_not_found.csv'
    nf = {r['name'].strip().upper(): r['outcome'] for r in csv.DictReader(open(nf_path, encoding='utf-8'))} if nf_path.exists() else {}
    back = []
    for e in ents:
        if e['profiled'] == 'yes' or e['name'].strip().upper() in nf: continue
        n = int(e['accounts']); types = e['types'].split(',')
        score = n * 3 + (5 if '0' in types else 0) + (3 if e['mailbox_domain'] else 0) + (2 if e['sector_guess'] else 0)
        back.append((score, e))
    back.sort(key=lambda x: (-x[0], x[1]['name']))
    with open(ROOT / 'data/research_backlog.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['priority', 'entity_id', 'name', 'accounts', 'mailbox_domain', 'sector_guess', 'type_codes', 'source_rows', 'claimed_by', 'status'])
        for i, (s, e) in enumerate(back[:200], start=1):
            w.writerow([i, e['entity_id'], e['name'], e['accounts'], e['mailbox_domain'], e['sector_guess'], e['types'], e['rows'], '', 'open'])
    # full ranked directory of every entity (profiled first, then by score)
    ranked = []
    for e in ents:
        n = int(e['accounts']); types = e['types'].split(',')
        score = n * 3 + (5 if '0' in types else 0) + (3 if e['mailbox_domain'] else 0) + (2 if e['sector_guess'] else 0) + (2 if int(e['role']) else 0)
        ranked.append((e['profiled'] != 'yes', e['name'].strip().upper() not in nf, -score, e['name'], score, e))
    ranked.sort(key=lambda x: x[:4])
    with open(ROOT / 'data/entities_ranked.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['rank', 'entity_id', 'name', 'status', 'fit_score', 'accounts', 'mailbox_domain', 'sector_guess', 'type_codes', 'source_rows'])
        for i, (_, _, _, _, sc, e) in enumerate(ranked, start=1):
            w.writerow([i, e['entity_id'], e['name'], 'researched' if e['profiled'] == 'yes' else ('searched, nothing found' if e['name'].strip().upper() in nf else 'not yet searched'), sc, e['accounts'], e['mailbox_domain'], e['sector_guess'], e['types'], e['rows']])
    N = S['total']; kind = S['kind']; ck = S['contact_kind']; idc = S['id_class']
    ext = idc['regular'] + idc['one_off']
    reg = S['by_idclass_contact']['regular']; one = S['by_idclass_contact']['one_off']
    ext_none = reg.get('none', 0) + one.get('none', 0); ext_cons = reg.get('consumer', 0) + one.get('consumer', 0)
    ext_role = reg.get('role', 0) + one.get('role', 0); ext_person = reg.get('person', 0) + one.get('person', 0)
    big = [p for p in profiles if (p.get('tier') or 'large') == 'large']
    emps = [num(p['employees']) for p in big if num(p['employees'])]
    revs = [num(p['revenue_aud_m']) for p in big if num(p['revenue_aud_m'])]
    own = C.Counter(bucket(p['ownership']) for p in profiles)
    sec = C.Counter(p['sector'] for p in profiles)
    conf = C.Counter(p['confidence'].split()[0].strip(':,(') for p in profiles)
    listed = sum(1 for p in profiles if p['listed'] == 'Y')
    comp_rows = kind['company']; prof_comp_rows = len(prof_rows)
    L = []
    A = L.append
    A('# Supplier master: fundamental analysis and statistics\n')
    A(f'Generated from `analysis/stats.json`, `data/entities.csv` and {len(profiles)} files in `research/`. Rebuild with `python scripts/build_report.py`.\n')
    A('## 1. What the file is\n')
    A(f'An export of {N:,} records from an ERP supplier master (field names such as `IDSUNO`, `IDSUNM`, `IDSUTY` and `CBEMAL`). Each row is a business, person or code that can be paid. The email column is where remittance advice is sent. The `sendMail` column is empty on every row, so the file records no sends.\n')
    A('| Record class (from the ID prefix) | Rows | Share | Meaning |\n|---|---:|---:|---|')
    for k, m in [('regular', 'Numbered supplier'), ('one_off', 'ID starts `OF`, probably one-off suppliers (inferred)'), ('employee', 'ID starts `EMP`, employee expense payees'), ('cost_centre', 'ID starts `Z`, internal cost-centre codes such as service departments')]:
        A(f'| {k.replace("_", " ")} | {idc[k]:,} | {pct(idc[k], N)} | {m} |')
    A('')
    A(f'External suppliers (numbered plus one-off) are **{ext:,}** rows. The rest are internal.\n')
    A('## 2. Can suppliers be reached for remittance advice?\n')
    A('| Contact kind | All rows | External suppliers only |\n|---|---:|---:|')
    for k, label in [('role', 'Role mailbox (accounts@, remittance@)'), ('person', 'Named person'), ('consumer', 'Consumer mail (Gmail, Bigpond and similar)'), ('internal', 'Host-company address'), ('none', 'No email')]:
        ev = {'role': ext_role, 'person': ext_person, 'consumer': ext_cons, 'none': ext_none, 'internal': reg.get('internal', 0) + one.get('internal', 0)}[k]
        A(f'| {label} | {ck[k]:,} ({pct(ck[k], N)}) | {ev:,} ({pct(ev, ext)}) |')
    t0 = S['by_type_contact']['0']; t2 = S['by_type_contact']['2']
    A(f'\n- Type code 0 has {t0.get("none", 0)} of {S["type_code"]["0"]} rows ({pct(t0.get("none", 0), S["type_code"]["0"])}) with no email. Type code 2 has {t2.get("none", 0)} of {S["type_code"]["2"]:,} ({pct(t2.get("none", 0), S["type_code"]["2"])}).')
    A(f'- {ext_cons} external supplier rows use consumer mail. For a payee this is also a fraud-control signal: remittance and bank-change emails go to a personal inbox.')
    A(f'- {ck["internal"]} rows use a host-company address; {S["by_idclass_contact"]["employee"].get("internal", 0)} of them are employee rows, which is expected. {S["by_idclass_contact"]["employee"].get("consumer", 0)} employee rows use consumer mail.')
    A('\n## 3. Data hygiene\n')
    A('| Check | Result |\n|---|---|')
    A(f'| `sendMail` populated | {S["send_mail_filled"]} of {N:,} rows |')
    A(f'| Names at the 36-character limit (likely truncated) | {S["name_at_limit"]} |')
    A(f'| Company names appearing more than once | {S["dup_names"]} names across {S["dup_name_rows"]} rows |')
    A(f'| Mailboxes shared by 2+ company rows | {S["shared_mailboxes"]} mailboxes covering {S["shared_mailbox_accounts"]} rows |')
    A(f'| Rows with no phone | {S["no_phone"]} |')
    A(f'| Distinct mailbox domains | {S["mailbox_domains_unique"]:,} |')
    A(f'| Company-like names grouped into entities | {S["entities"]:,} entities, {S["entities_multi"]} with more than one row |\n')
    A('Largest groups by row count:\n')
    A('| Entity | Rows | Mailbox domain |\n|---|---:|---|')
    for e in sorted(ents, key=lambda e: -int(e['accounts']))[:15]:
        A(f'| {e["name"]} | {e["accounts"]} | {e["mailbox_domain"] or "none"} |')
    A('\nGrouping uses the mailbox domain, else the first two meaningful words of the name. It is automatic, so check a group before acting on it.\n')
    A('## 4. What the suppliers do (keyword estimate)\n')
    A(f'Guessed from words in company names. {S["company_no_sector"]:,} of {comp_rows:,} company rows gave no clue, so read this as a floor, not a share.\n')
    A('| Sector guess | Rows |\n|---|---:|')
    for k, v in sorted(S['sector_guess'].items(), key=lambda kv: -kv[1]): A(f'| {k} | {v} |')
    A('\n## 5. Research coverage\n')
    A(f'- Profiled companies: **{len(profiled := profiles)}**, covering **{prof_comp_rows}** source rows ({pct(prof_comp_rows, comp_rows)} of company rows).')
    A(f'- Entities profiled: {sum(1 for e in ents if e["profiled"] == "yes")} of {len(ents):,} ({pct(sum(1 for e in ents if e["profiled"] == "yes"), len(ents))}).')
    tiers = C.Counter((p.get('tier') or 'large') for p in profiles)
    A(f'- By tier: {tiers.get("large", 0)} large or national names, {tiers.get("small-mid", 0)} small and mid-size companies (the tier that matters most for new clients).')
    A(f'- Every other entity is listed with a fit score in `data/entities_ranked.csv` ({len(ents):,} rows). Statuses: researched, searched with nothing found (kept in the list), or not yet searched.')
    A('- The remaining entities are mostly small local trades with little public information. `data/research_backlog.csv` ranks the next 200 by group size, type code and mailbox quality.')
    A('- Confidence of the profiles: ' + ', '.join(f'{k} {v}' for k, v in conf.most_common()) + '.\n')
    A('## 6. Fundamentals of the profiled set\n')
    A('Descriptive only. Public figures are third-party estimates in many cases and were not collected for every company, so each statistic states how many companies it rests on.\n')
    A('| Ownership | Companies | Share |\n|---|---:|---:|')
    for k, v in own.most_common(): A(f'| {k} | {v} | {pct(v, len(profiles))} |')
    A(f'\n- Listed on a stock exchange: {listed} of {len(profiles)}.')
    if emps: A(f'- Employees known for {len(emps)} companies: median {st.median(emps):,.0f}, mean {st.mean(emps):,.0f}, largest {max(emps):,.0f}, smallest {min(emps):,.0f}.')
    if revs: A(f'- Revenue (A$ million) known for {len(revs)} companies: median {st.median(revs):,.0f}, largest {max(revs):,.0f}, smallest {min(revs):,.1f}.')
    A('\n| Sector (profiled) | Companies |\n|---|---:|')
    for k, v in sec.most_common(): A(f'| {k} | {v} |')
    sm = [p for p in profiles if p.get('tier') == 'small-mid']
    if sm:
        A('\n## 7. Small and mid-size companies\n')
        A('These are the companies most likely to become clients of a small software team. For each, the profile lists how the business works and where software could help. The opportunity notes are inferences from public descriptions, not statements by the companies.\n')
        A('| Company | Size | Sector | HQ | Confidence |\n|---|---|---|---|---|')
        for p in sorted(sm, key=lambda p: p['name']):
            A(f"| [{p['name']}](../research/{p['slug']}.md) | {p.get('size_band', '')} | {p['sector']} | {p['hq']} | {p['confidence'].split(':')[0]} |")
        opp = C.Counter()
        for p in sm:
            m = re.search(r'## Where software could help[^\n]*\n\n(.*?)\n\nSource-file', p['body'], re.S)
            if m:
                for line in m.group(1).split('\n'):
                    t = line.lstrip('- ').lower()
                    for key, label in [('schedul', 'Scheduling and job status'), ('track', 'Tracking (parts, jobs, deliveries)'), ('compliance', 'Compliance and maintenance records'), ('duplicate', 'Duplicate or merged vendor records'), ('quote', 'Quoting and ordering'), ('remittance', 'Remittance contact per group')]:
                        if key in t: opp[label] += 1
        if opp:
            A('\nRecurring themes in the opportunity notes (count of mentions):\n')
            A('| Theme | Mentions |\n|---|---:|')
            for k, v in opp.most_common(): A(f'| {k} | {v} |')

    A('- Contact kinds come from rules on the email text. No address was tested or contacted.')
    A('- Record classes come from ID prefixes. `OF` as one-off is an inference.')
    A('- Fundamentals combine company pages, IBISWorld and similar profiles. Figures from different years should not be added together without care.')
    A('- This is business analysis for payment and master-data work. It is not investment advice.')
    (ROOT / 'analysis/REPORT.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
    print('profiles', len(profiles), 'backlog', min(200, len(back)))

if __name__ == '__main__':
    main()
