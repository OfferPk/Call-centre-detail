import json,pathlib,re,sys,collections
root=pathlib.Path(__file__).resolve().parents[1]
errors=[]
def load(p):
    try:return json.loads((root/p).read_text(encoding='utf-8'))
    except Exception as e:errors.append(f"{p}: invalid JSON {e}");return None
summary=load('data/summary.json')
shards={'Schools':'data/schools.json','Colleges & Institutes':'data/colleges.json','Universities':'data/universities.json','Hospitals/Labs/Pharmacies':'data/health.json','Banks/Finance/Insurance':'data/banks-finance.json','Govt/Courts/Utilities':'data/govt-utilities.json','Hotels/Food/Retail/Fuel-Auto':'data/retail-hospitality.json'}
allrows=[];total=0
cc=load('data/call-centres.json') or []
if len(cc)!=4380:errors.append(f"Call Centres {len(cc)} != 4380")
total+=len(cc)
cckeys={(x.get('n','').lower().strip(),x.get('c','').lower()) for x in cc}
ccphones={(re.sub(r'\D','',x.get('p','')),x.get('c','').lower()) for x in cc if x.get('p')}
for cat,path in shards.items():
    rows=load(path) or [];total+=len(rows);allrows+=rows
    exp=summary['categories'][cat]
    if len(rows)!=exp['total']:errors.append(f"{cat} count {len(rows)} != summary {exp['total']}")
    if sum(bool(x.get('phone')) for x in rows)!=exp['phone']:errors.append(f"{cat} phone count mismatch")
    for x in rows:
        if not x.get('source') or not x.get('fetched'):errors.append(f"missing source/fetched {x.get('name')}")
        ph=re.sub(r'[\s-]','',x.get('phone',''))
        if re.match(r'^(?:\+?92|0)3\d{9}$',ph) and '111' not in ph[2:6]:
            errors.append(f"personal mobile {x.get('name')} {x.get('phone')}")
keys=[(x['name'].lower().strip(),x['city'].lower()) for x in allrows]
dups=[k for k,c in collections.Counter(keys).items() if c>1]
if dups:errors.append(f"duplicate name+city {dups[:10]}")
for x in allrows:
    if (x['name'].lower().strip(),x['city'].lower()) in cckeys:errors.append(f"CC collision {x['name']}")
if total!=summary['total']:errors.append(f"total {total} != summary {summary['total']}")
html=(root/'index.html').read_text(encoding='utf-8')+(root/'data/articles.json').read_text(encoding='utf-8') if (root/'data/articles.json').exists() else (root/'index.html').read_text(encoding='utf-8')
if 'فرخ' not in html:errors.append('article فرخ missing')
if 'فاروق' in html:errors.append('article فاروق present')
if errors:
    print('\n'.join(errors[:100]));sys.exit(1)
print(f"OK total={total} cc={len(cc)} noncc={len(allrows)} duplicates=0 personal_mobiles=0 source_missing=0")
