#!/usr/bin/env python3
"""Turn the raw supplier-master export into a sanitized, shareable dataset.

Usage:  python scripts/analyze.py path/to/Email_logs_latest.xlsx

Reads the xlsx (columns IDSUNO.1, IDSUTY, IDSUNM, IDPHNO, CBEMAL, sendMail ...), classifies every row,
and writes data/accounts_sanitized.csv, data/entities.csv and analysis/stats.json.
No email address, phone number, supplier number or personal name is written out.
The raw file itself must never be committed.
"""
import sys, re, csv, json, pathlib, collections as C
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent

CONSUMER = {'gmail.com','hotmail.com','outlook.com','live.com','live.com.au','yahoo.com','yahoo.com.au','bigpond.com','bigpond.net.au','bigpond.com.au','optusnet.com.au','ozemail.com.au','iinet.net.au','westnet.com.au','internode.on.net','tpg.com.au','hotkey.net.au','outlook.com.au','icloud.com','msn.com','aol.com','netspace.net.au','dodo.com.au','people.net.au','hotmail.com.au','ymail.com','me.com','westnet.net.au','iprimus.com.au','telstra.com','tpgi.com.au','aapt.net.au','exemail.com.au','iinet.com.au','fastmail.com','proton.me','protonmail.com'}
ROLE = re.compile(r'(account|^ar\b|^ar[._-]|[._-]ar$|^ap\b|credit|debtor|remit|payment|eft|receiv|payable|admin|info|enquir|office|sales|^mail|finance|billing|invoice|reception|service|orders|support|^hr|team|dept|shared|^cs\b)', re.I)
CORP = re.compile(r'\b(PTY|P/L|LTD|LIMITED|GROUP|INC|CORP|CORPORATION|CO|COMPANY|SERVICES|ENGINEERING|TRANSPORT|HAULAGE|TRUCK|TRUCKS|MINING|CONSTRUCTION|ELECTRICAL|INDUSTRIES|HOLDINGS|AUSTRALIA|AUSTRALIAN|COUNCIL|SHIRE|ASSOCIATION|SUPPLIES|REPAIRS|TRADING|ENTERPRISES|CONTRACTING|CONTRACTORS|MACHINERY|EQUIPMENT|FREIGHT|LOGISTICS|PLUMBING|POWER|TOOLS|HIRE|MOTORS|DIESEL|HYDRAULICS|HOSE|WELDING|FABRICATION|FABRICATIONS|TRAILER|TRAILERS|SOLUTIONS|SYSTEMS|TECHNOLOGIES|ENERGY|GAS|OIL|WATER|EARTHMOVING|EXCAVATIONS|CIVIL|PLANT|FARMS|FARM|PASTORAL|SECURITY|CLEANING|WASTE|MARINE|AVIATION|RAIL|LOCKSMITHS)\b', re.I)
SECTORS = {
 'Transport & logistics': r'TRANSPORT|HAULAGE|FREIGHT|LOGISTIC|TRUCKING|TRUCK|CARRIER|CARTAGE|COACH|\bBUS\b|COURIER|TRAILER|TOWING|EXPRESS|REMOVAL',
 'Mining & resources': r'MINING|\bMINE\b|MINERAL|RESOURCES|QUARR|COAL|GOLD|PETROLEUM|DRILLING|\bBORE',
 'Construction & civil': r'CONSTRUCT|CIVIL|EARTHMOV|EXCAVAT|BUILD|CONCRETE|CRANE|DEMOLIT|ROAD|PAVING|CONTRACT',
 'Electrical & power': r'ELECTR|POWER|GENERAT|BATTER|ENERGY|SOLAR|SWITCH',
 'Engineering & fabrication': r'ENGINEER|FABRIC|WELD|MACHIN|TOOLING|DIECAST|STEEL|METAL|MECHANICAL',
 'Parts, hydraulics & supplies': r'HYDRAUL|HOSE|PIRTEK|SUPPLIES|SPARES|PARTS|BEARING|FILTER|TYRE|AUTO|MOTORS|MOTOR|DIESEL|RADIATOR|EXHAUST|TOOLS',
 'Agriculture & rural': r'FARM|AGRI|PASTORAL|RURAL|CATTLE|STATION|HARVEST|LAWN|GARDEN|IRRIGAT',
 'Government, health & community': r'COUNCIL|SHIRE|GOVERN|AMBULANCE|HOSPITAL|HEALTH|CLINIC|SCHOOL|UNIVERS|ASSOCIATION|FIRE|POLICE|AUSTRALIA POST|HORIZON POWER|FIRST AID',
 'Property, facilities & services': r'FACILIT|PROPERTY|REAL ESTATE|COLLIERS|RAY WHITE|CLEAN|PEST|SECURITY|LOCKSM|JANI|HIRE|RENTAL|WASTE|PLUMB',
}
STOP = r'\b(PTY|P/L|PL|LTD|LIMITED|T/A|ATF|THE|AUSTRALIA|AUST|AUSTRALIAN|AUSTRALASIA|QLD|NSW|VIC|WA|SA|TAS|NT|INC|GROUP|HOLDINGS|SERVICES|SERVICE|CO|COMPANY|AND)\b'

def idclass(i):
    if i.startswith('EMP'): return 'employee'
    if i.startswith('OF'): return 'one_off'
    if i.startswith('Z'): return 'cost_centre'
    return 'regular'

def root(n):
    n = re.sub(r'\(.*?\)', '', n.upper()); n = re.sub(r'[^A-Z0-9 ]', ' ', n); n = re.sub(r'\b\d+\b', ' ', n); n = re.sub(STOP, ' ', n)
    return ' '.join(n.split()[:2])

def phone_region(p):
    d = re.sub(r'\D', '', p or '')
    if d.startswith('61'): d = d[2:]
    if d.startswith('0'): d = d[1:]
    if len(d) < 8: return 'unknown'
    return {'2': 'NSW/ACT', '3': 'VIC/TAS', '7': 'QLD', '8': 'SA/WA/NT'}.get(d[:1], 'unknown')

def profiled_rows():
    rows = set()
    for f in (ROOT / 'research').glob('*.md'):
        m = re.search(r'^rows:\s*(.*)$', f.read_text(encoding='utf-8'), re.M)
        if m: rows |= {int(x) for x in re.findall(r'\d+', m.group(1))}
    return rows

def main(xlsx):
    ws = openpyxl.load_workbook(xlsx, read_only=True).active
    hdr = None; recs = []
    for n, r in enumerate(ws.iter_rows(values_only=True), start=1):
        if n == 1: hdr = list(r); continue
        d = dict(zip(hdr, r))
        recs.append(dict(row=n, id=str(d.get('IDSUNO.1') or ''), type=d.get('IDSUTY'), name=str(d.get('IDSUNM') or '').strip(),
                         phone=str(d.get('IDPHNO') or ''), email=str(d.get('CBEMAL') or '').strip(), send=str(d.get('sendMail') or '')))
    prof = profiled_rows()
    for r in recs:
        e = r['email'].lower(); dom = e.split('@')[-1] if '@' in e else ''
        r['domain'] = dom
        if not e: r['ek'] = 'none'
        elif dom in CONSUMER: r['ek'] = 'consumer'
        elif ROLE.search(e.split('@')[0]): r['ek'] = 'role'
        else: r['ek'] = 'person'
        r['idc'] = idclass(r['id'])
        # internal company mailbox: mailbox domain shared with the host business, detected as the domain of employee rows
        r['sector'] = ''
    emp_dom = C.Counter(r['domain'] for r in recs if r['idc'] == 'employee' and r['domain'])
    host = {d for d, c in emp_dom.items() if c >= 20 and d not in CONSUMER}
    for r in recs:
        if r['domain'] in host: r['ek'] = 'internal'
        if r['idc'] in ('employee', 'cost_centre'): r['kind'] = r['idc']
        elif CORP.search(r['name']) or r['row'] in prof: r['kind'] = 'company'
        else: r['kind'] = 'other'
        if r['kind'] == 'company':
            for k, p in SECTORS.items():
                if re.search(p, r['name'].upper()): r['sector'] = k; break
    # entities: company rows grouped by business mailbox domain, else name root
    groups = C.defaultdict(list)
    for r in recs:
        if r['kind'] != 'company': continue
        key = r['domain'] if r['domain'] and r['ek'] in ('role', 'person') else 'n:' + root(r['name'])
        groups[key].append(r)
    ent_of = {}; ents = []
    for i, (k, v) in enumerate(sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])), start=1):
        eid = f'E{i:04d}'
        for r in v: ent_of[r['row']] = eid
        mix = C.Counter(x['ek'] for x in v)
        ents.append(dict(entity_id=eid, name=v[0]['name'], accounts=len(v), rows=' '.join(str(x['row']) for x in v),
                         mailbox_domain=(k if not k.startswith('n:') else ''), role=mix['role'], person=mix['person'], consumer=mix['consumer'], none=mix['none'],
                         types=','.join(sorted({str(x['type']) for x in v})), sector_guess=next((x['sector'] for x in v if x['sector']), ''),
                         profiled='yes' if any(x['row'] in prof for x in v) else 'no'))
    with open(ROOT / 'data/accounts_sanitized.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['row_ref', 'name', 'type_code', 'kind', 'id_class', 'contact_kind', 'mailbox_domain', 'sector_guess', 'entity_id'])
        for r in recs:
            show = r['kind'] in ('company', 'cost_centre')
            w.writerow([r['row'], r['name'] if show else '[withheld]', r['type'], r['kind'], r['idc'], r['ek'],
                        r['domain'] if r['kind'] == 'company' and r['ek'] in ('role', 'person') else '', r['sector'], ent_of.get(r['row'], '')])
    with open(ROOT / 'data/entities.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(ents[0].keys())); w.writeheader(); w.writerows(ents)
    # stats
    N = len(recs); S = {'total': N}
    S['id_class'] = dict(C.Counter(r['idc'] for r in recs)); S['kind'] = dict(C.Counter(r['kind'] for r in recs))
    S['contact_kind'] = dict(C.Counter(r['ek'] for r in recs)); S['type_code'] = dict(C.Counter(str(r['type']) for r in recs))
    S['by_type_contact'] = {t: dict(C.Counter(r['ek'] for r in recs if str(r['type']) == t)) for t in ('0', '2')}
    S['by_idclass_contact'] = {k: dict(C.Counter(r['ek'] for r in recs if r['idc'] == k)) for k in S['id_class']}
    S['mailbox_domains_unique'] = len({r['domain'] for r in recs if r['domain']})
    mb = C.Counter(r['email'].lower() for r in recs if r['ek'] in ('role', 'person') and r['kind'] == 'company')
    S['shared_mailboxes'] = sum(1 for c in mb.values() if c > 1); S['shared_mailbox_accounts'] = sum(c for c in mb.values() if c > 1)
    dd = C.Counter(r['email'].lower().split('@')[1] for r in recs if r['ek'] in ('role', 'person') and r['kind'] == 'company' and mb[r['email'].lower()] > 1)
    S['shared_by_domain'] = dd.most_common(10)
    S['top_domains'] = C.Counter(r['domain'] for r in recs if r['kind'] == 'company' and r['ek'] in ('role', 'person')).most_common(12)
    S['name_at_limit'] = sum(1 for r in recs if len(r['name']) >= 36)
    nm = C.Counter(r['name'].lower() for r in recs if r['name'] not in ('', '...') and r['kind'] == 'company')
    S['dup_names'] = sum(1 for c in nm.values() if c > 1); S['dup_name_rows'] = sum(c for c in nm.values() if c > 1)
    S['no_phone'] = sum(1 for r in recs if not re.sub(r'\D', '', r['phone']))
    S['phone_region'] = dict(C.Counter(phone_region(r['phone']) for r in recs))
    S['sector_guess'] = dict(C.Counter(r['sector'] for r in recs if r['sector']))
    S['company_no_sector'] = sum(1 for r in recs if r['kind'] == 'company' and not r['sector'])
    S['entities'] = len(ents); S['entities_multi'] = sum(1 for e in ents if e['accounts'] > 1)
    S['send_mail_filled'] = sum(1 for r in recs if r['send'].strip())
    (ROOT / 'analysis/stats.json').write_text(json.dumps(S, indent=1), encoding='utf-8')
    print('rows', N, 'entities', len(ents)); print(json.dumps(S['kind']), json.dumps(S['id_class']), json.dumps(S['contact_kind']))

if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    main(sys.argv[1])
