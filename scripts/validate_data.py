import json,pathlib,re,sys,collections
root=pathlib.Path(__file__).resolve().parents[1]
errors=[]
def load(p):
    try:return json.loads((root/p).read_text(encoding='utf-8'))
    except Exception as e:errors.append(f"{p}: invalid JSON {e}");return None
summary=load('data/summary.json')
import importlib.util as _iu
_sp=_iu.spec_from_file_location('cats',root/'scripts/classify_categories.py');_cm=_iu.module_from_spec(_sp);_sp.loader.exec_module(_cm)
shards={k:v for k,v in _cm.FILES.items() if k!='Call Centres'}
allrows=[];total=0
cc=load('data/call-centres.json') or []
if len(cc)<4380:errors.append(f"Call Centres {len(cc)} < preserved 4380")
if len(cc)!=summary['categories']['Call Centres']['total']:errors.append(f"Call Centres {len(cc)} != summary {summary['categories']['Call Centres']['total']}")
ccstats=load('data/cc-stats.json') or {}
if ccstats.get('total')!=len(cc):errors.append(f"cc-stats total {ccstats.get('total')} != Call Centres {len(cc)}")
for _k,_exp in [('reg',sum(x.get('s')=='R' for x in cc)),('notreg',sum(x.get('s')=='N' for x in cc)),('amb',sum(x.get('s')=='A' for x in cc)),('unchecked',sum(not x.get('s') for x in cc)),('red',sum(x.get('t')=='RED' for x in cc)),('yel',sum(x.get('t')=='YELLOW' for x in cc)),('newc',sum(bool(x.get('nw')) for x in cc))]:
    if ccstats.get(_k)!=_exp:errors.append(f"cc-stats {_k} {ccstats.get(_k)} != {_exp}")
if sum(x.get('n',0) for x in ccstats.get('cityStats',[]))+sum(x.get('c')=='—' for x in cc)!=len(cc):errors.append('cc-stats cityStats + blank-city != Call Centres total')
_ccdup=[k for k,c in collections.Counter((x.get('n','').lower().strip(),x.get('c','').lower(),x.get('a','').lower().strip()) for x in cc).items() if c>1]
if _ccdup:errors.append(f"duplicate Call Centre name+city+address {_ccdup[:10]}")
for x in cc:
    if x.get('nw') and x.get('d','')>='2026-12-30' and not x.get('src'):errors.append(f"new Call Centre missing source {x.get('n')}")
total+=len(cc)
cckeys={(x.get('n','').lower().strip(),x.get('c','').lower(),x.get('a','').lower().strip()) for x in cc}
ccphones={(re.sub(r'\D','',x.get('p','')),x.get('c','').lower()) for x in cc if x.get('p')}
for cat,path in shards.items():
    rows=[]
    for _f in summary['categories'][cat].get('files',[path]): rows+=load(_f) or []
    total+=len(rows);allrows+=rows
    exp=summary['categories'][cat]
    if len(rows)!=exp['total']:errors.append(f"{cat} count {len(rows)} != summary {exp['total']}")
    if sum(bool(x.get('phone')) for x in rows)!=exp['phone']:errors.append(f"{cat} phone count mismatch")
    for x in rows:
        if not x.get('source') or not x.get('fetched'):errors.append(f"missing source/fetched {x.get('name')}")
        ph=re.sub(r'[\s-]','',x.get('phone',''))
        if re.match(r'^(?:\+?92|0)3\d{9}$',ph) and '111' not in ph[2:6] and cat not in ('Bike Spare Parts Shops','Rent a Car','Police Stations','Police Offices (IG/DIG/DPO)','Car Spare Parts Shops','Car Workshops & Mechanics','Marriage Halls & Banquets','Mobile & Electronics Shops','Grocery & Supermarkets','Hotels','Food & Restaurants','Bakeries & Sweets','Furniture Shops','Hardware & Building Material','Tyre & Battery Shops','Salons & Beauty Parlours','Printing & Photocopy Shops','Courier & Cargo Offices','Driving Schools','General Businesses & Services','Retail & Shops','IT & Software','Real Estate & Construction','Finance & Exchange','Pharmacies & Chemists','Hospitals & Clinics','Labs & Diagnostics','Telecom & Internet','NGOs & Welfare','Media & Entertainment','Sports & Fitness','Insurance','Travel & Transport','Fuel & Auto'):  # public business/office numbers only; Govt/Schools/Banks/Courts/Utilities excluded
            errors.append(f"personal mobile {x.get('name')} {x.get('phone')}")
keys=[(x['name'].lower().strip(),x['city'].lower(),x.get('address','').lower().strip()) for x in allrows]
dups=[k for k,c in collections.Counter(keys).items() if c>1]
if dups:errors.append(f"duplicate name+city+address {dups[:10]}")
for x in allrows:
    if (x['name'].lower().strip(),x['city'].lower(),x.get('address','').lower().strip()) in cckeys:errors.append(f"CC collision {x['name']}")
if total!=summary['total']:errors.append(f"total {total} != summary {summary['total']}")
html=(root/'index.html').read_text(encoding='utf-8')+(root/'data/articles.json').read_text(encoding='utf-8') if (root/'data/articles.json').exists() else (root/'index.html').read_text(encoding='utf-8')
if 'فرخ' not in html:errors.append('article فرخ missing')
if 'فاروق' in html:errors.append('article فاروق present')
if errors:
    print('\n'.join(errors[:100]));sys.exit(1)

# Batch73: classifier fallback gate - no non-education record may sit in Colleges
import importlib.util
_spec=importlib.util.spec_from_file_location('cls',root/'scripts/classify_categories.py');_m=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(_m)
for x in allrows:
    if _m.classify(x)!=x.get('cat8'): errors.append(f"classifier mismatch {x['name']}: shard {x.get('cat8')} vs {_m.classify(x)}")
if errors:
    print('\n'.join(errors[:100]));sys.exit(1)
print(f"OK total={total} cc={len(cc)} noncc={len(allrows)} duplicates=0 personal_mobiles=0 source_missing=0 classifier=consistent")
