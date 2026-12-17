import re
OFFERS = [
 ("job","Job and work-order tracker","Quotes, job cards, status and costs in one place instead of paper, texts and spreadsheets.",
  ["job card","job cost","work order","repair job","job tracking","quote and job","job and","jobs","workshop","service work","service and repair"],
  "How do you track a job from enquiry to invoice today, and where does it go missing?"),
 ("parts","Parts and stock manager","Stock levels, reorder points, supplier orders and warranty claims tied to jobs.",
  ["parts","stock","inventory","reorder","materials","component","consumable","warranty","spare"],
  "How do you know when to reorder, and how often do you run out or double-order?"),
 ("fleet","Fleet and asset maintenance tracker","Service schedules, defects and costs per truck, trailer or machine, with reminders.",
  ["fleet","hire fleet","asset","maintenance","plant","equipment hire","prime mover","trailer","service schedule"],
  "How do you keep track of when each vehicle or machine is due for service?"),
 ("dispatch","Dispatch and roster scheduling","Who goes where and when, with a shared calendar, run sheets and customer updates.",
  ["schedul","dispatch","roster","allocation","booking","run sheet","route","callout","24/7","24 hour","mobile","depot"],
  "How do you plan the day's jobs or runs, and what happens when something changes?"),
 ("portal","Quote and online ordering portal","A website where customers request quotes, place orders and check status.",
  ["quot","ordering","order portal","online order","customer portal","portal","tender","e-commerce","online store","web portal","website"],
  "How do customers ask for quotes or place orders today, and how long does a quote take?"),
 ("backoffice","Back-office automation","Invoice matching, purchase orders, timesheets and subcontractor payments without re-keying.",
  ["invoice","purchase order","timesheet","subcontract","payroll","fuel and toll","billing","accounts","remittance","procurement"],
  "How many hours a week go on re-typing invoices, timesheets or purchase orders?"),
 ("compliance","Compliance and inspection records","Inspections, licences, safety checks and audits recorded on a phone and ready for an auditor.",
  ["inspection","compliance","safety","certif","licen","nhvas","audit","accredit","esm","testing","chain of responsibility","fatigue","regulat"],
  "What compliance records must you keep, and how long does it take to find them for an audit?"),
]
ENTRY=("web","Website and enquiry form (entry offer)","A simple site with an enquiry form and a page per service, as a low-risk first project.",
  "Where do new enquiries come from now, and what do you lose when nobody answers?")
DISC=("disc","Discovery call first (large company)","Large firms have their own systems. Start by finding one team with a gap rather than pitching a product.",
  "Which team has a manual process that your central systems do not cover?")
JUNK=("old owner","vendor record","remittance contact","duplicate","same domain","shared mailbox","mailbox","name may","name cut","inference: vendor")
def lst(x):
    if isinstance(x,list): return [str(i) for i in x]
    return []
def pitch(p):
    opps=[o for o in lst(p.get('opps')) if not any(j in o.lower() for j in JUNK)]
    proc=lst(p.get('process')); about=(p.get('about') or '')+' '+(p.get('sector') or '')
    sc={}
    for oid,_n,_d,kws,_q in OFFERS:
        s=0
        for k in kws:
            for o in opps:
                if k in o.lower(): s+=3
            for q in proc:
                if k in q.lower(): s+=2
            if k in about.lower(): s+=1
        sc[oid]=s
    ranked=sorted(OFFERS,key=lambda o:-sc[o[0]])
    top=ranked[0]; best=sc[top[0]]
    tier=p.get('tier'); size=(p.get('size') or '').lower()
    if best==0:
        main = DISC if tier=='large' else ENTRY
        sec=None; best=0
        mid=main[0]; nm=main[1]; q=main[3]
    else:
        main=top; mid=top[0]; nm=top[1]; q=top[4]
        sec=ranked[1] if sc[ranked[1][0]]>=max(2,best*0.5) else None
        if tier=='large' and best<4: main=DISC; mid='disc'; nm=DISC[1]; q=DISC[3]; sec=top
    conf=(p.get('conf') or '').lower()
    ev=20 if conf.startswith('good') else 12 if conf.startswith('medium') else 5
    fit=8 if tier=='large' else 20 if ('mid' in size and 'large' in size) else 25
    sig=min(best,10)*3
    cov=(10 if opps else 0)+(5 if proc else 0)
    score=min(100,fit+sig+ev+cov)
    band='Strong' if score>=65 else 'Worth a call' if score>=45 else 'Later'
    why=[]
    if opps: why.append('Research notes: '+'; '.join(opps[:2]).rstrip('.')+'.')
    if proc: why.append('How they work: '+proc[0].rstrip('.')+'.')
    if not why: why.append('No specific need found in public sources; the offer is a starting point to test.')
    return dict(fit=fit,ev=ev,offer=mid,offer_name=nm,offer2=(sec[0] if sec else ''),offer2_name=(sec[1] if sec else ''),score=score,band=band,why=' '.join(why),ask=q,signal=best)
if __name__=='__main__':
    import json,collections as C
    P=json.load(open('allp3.json',encoding='utf-8'))
    R=[pitch(p) for p in P]
    print(C.Counter(r['offer'] for r in R)); print(C.Counter(r['band'] for r in R))
    print(C.Counter((p['tier'],r['band']) for p,r in zip(P,R)))
    for p,r in sorted(zip(P,R),key=lambda x:-x[1]['score'])[:8]: print(r['score'],p['name'][:40],'|',r['offer_name'],'|',r['why'][:140])
