"""Official-source enrichment helper.
Input JSON list: {name,city,phone,address,website,source,fetched}
Rules: fill only empty fields, never overwrite, landline/UAN/toll-free only,
no personal mobiles, source+fetched required. Prints exact applied count.
Usage: python3 scripts/enrich_records.py fills.json
"""
import json,pathlib,re,sys
root=pathlib.Path(__file__).resolve().parents[1]
fills=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
applied=0
for shard in (root/'data').glob('*.json'):
    rows=json.loads(shard.read_text(encoding='utf-8'))
    if not isinstance(rows,list) or not rows or 'name' not in rows[0]:continue
    changed=False
    for f in fills:
        if not f.get('source') or not f.get('fetched'):continue
        ph=re.sub(r'[\s-]','',f.get('phone',''))
        if re.match(r'^(?:\+?92|0)3\d{9}$',ph) and '111' not in ph[2:6]:continue
        for x in rows:
            if x['name'].lower()==f['name'].lower() and x['city'].lower()==f['city'].lower():
                for k in ('phone','address','website'):
                    if f.get(k) and not x.get(k):x[k]=f[k];applied+=1;changed=True
    if changed:shard.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
print(f"applied={applied}")
