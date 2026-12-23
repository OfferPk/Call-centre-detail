"""Rebuild category shards + summary from existing records (zero deletion).
Usage: python3 scripts/reclassify.py <version> [extra_records.json ...]
Extra records are deduped by name+city against all existing + call centres.
Schools/Universities/Call Centres shards are preserved as-is.
"""
import json, pathlib, sys, collections, datetime
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from classify_categories import classify, GENERAL, CATS, FILES
root = pathlib.Path(__file__).resolve().parents[1]
version = sys.argv[1]
SHARDS = FILES
OLD = ['data/health.json','data/banks-finance.json','data/govt-utilities.json','data/retail-hospitality.json']
def load(p):
    f=root/p
    return json.loads(f.read_text(encoding='utf-8')) if f.exists() else []
cc = load('data/call-centres.json')
schools, unis = load(SHARDS['Schools']), load(SHARDS['Universities'])
pool = []
seen=set()
for path in list(SHARDS.values())+OLD:
    if path in ('data/call-centres.json','data/schools.json','data/universities.json') or path in seen: continue
    seen.add(path); pool += load(path)
# exact-copy dedupe (old combined shards + new named shards may overlap during migration)
_seen=set();_pool=[]
for x in pool:
    k=(x['name'].lower().strip(),x['city'].lower(),(x.get('address') or '').lower(),x.get('phone') or '')
    if k in _seen: continue
    _seen.add(k);_pool.append(x)
pool=_pool
before = len(cc)+len(schools)+len(unis)+len(pool)
keys = {(x['name'].lower().strip(), x['city'].lower()) for x in schools+unis+pool}
keys |= {(x.get('n','').lower().strip(), x.get('c','').lower()) for x in cc}
added = 0
for extra_path in sys.argv[2:]:
    for x in json.loads(pathlib.Path(extra_path).read_text(encoding='utf-8')):
        k = (x['name'].lower().strip(), x['city'].lower())
        if k in keys: continue
        keys.add(k); pool.append(x); added += 1
buckets = collections.defaultdict(list)
for x in pool:
    cat = classify(x); x['cat8'] = cat; buckets[cat].append(x)
cats = {}
def stats(rows, path):
    cc=collections.Counter(x['city'] for x in rows)
    # Halka summary: dashboard sirf Islamabad/Rawalpindi counts istemal karta hai;
    # shehar-wise tafseel category shard se computed hoti hai (police city dashboard sameet).
    return {'total':len(rows),'phone':sum(bool(x.get('phone')) for x in rows),
            'address':sum(bool(x.get('address')) for x in rows),
            'website':sum(bool(x.get('website')) for x in rows),
            'cityCount':len(cc),
            'cities':{k:cc.get(k,0) for k in ('Islamabad','Rawalpindi')},'file':path}
cats['Call Centres'] = {'total':len(cc),'phone':sum(bool(x.get('p')) for x in cc),
  'address':sum(bool(x.get('a')) for x in cc),'website':sum(bool(x.get('w')) for x in cc),
  'cityCount':len({x.get('c','') for x in cc}),'cities':{k:sum(1 for x in cc if x.get('c')==k) for k in ('Islamabad','Rawalpindi')},'file':'data/call-centres.json'}
for cat, path in SHARDS.items():
    if cat=='Call Centres': continue
    rows = (schools+buckets.get('Schools',[])) if cat=='Schools' else (unis+buckets.get('Universities',[])) if cat=='Universities' else buckets.get(cat,[])
    for x in rows: x['cat8'] = cat
    (root/path).write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    cats[cat] = stats(rows, path)
cats = {k:cats[k] for k in CATS if k in cats}
summary = {'version':version,'lastUpdated':datetime.date.today().isoformat(),
  'total':sum(c['total'] for c in cats.values()),'categories':cats,
  'cityExpansion':{'Lahore':{'Universities':15,'file':'data/cities/lahore-universities.json'},
                   'Karachi':{'Universities':15,'file':'data/cities/karachi-universities.json'}}}
(root/'data/summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=1),encoding='utf-8')
print(f"before={before} added={added} after={summary['total']}")
for k,v in cats.items(): print(k, v['total'], 'phone', v['phone'])
assert summary['total'] == before + added, 'zero-deletion violated'
