import re
CATS=["Call Centres","Schools","Colleges & Institutes","Universities","Hospitals/Labs/Pharmacies","Banks/Finance/Insurance","Govt/Courts/Utilities","Hotels/Food/Retail/Fuel-Auto"]
def classify(x):
    n=x['name'].lower(); src=x.get('source','').lower()
    if x['category']=='School': return 'Schools'
    if x['category']=='University': return 'Universities'
    edu=bool(re.search(r'\b(college|institute|academy|school|university|polytechnic|tevta|navttc|training cent|seminary|madrasa)\b',n))
    # strong non-edu names first, but educational institutions stay colleges
    if not edu:
        if re.search(r'hospital|clinic|pharmacy|diagnostic|laborator|\blab\b|blood bank|\bbhu\b|\bmch\b|health cent|dispensary|dialysis|medical cent|dental cent|eye cent|cardiac cent',n): return 'Hospitals/Labs/Pharmacies'
        if re.search(r'\bbank\b|microfinance|insurance|takaful|money exchange|exchange compan|stock exchange|securities|broker|leasing|modaraba|easypaisa|jazzcash',n): return 'Banks/Finance/Insurance'
        if re.search(r'hotel|restaurant|cafe|bakery|marquee|banquet|petrol|filling station|\bcng\b|\blpg\b|fuel|supermarket|hypermarket|shopping mall|cinema|joyland|gymkhana|pizza|burger|grocery store|retail|auto workshop|motor workshop|tyre|showroom',n): return 'Hotels/Food/Retail/Fuel-Auto'
        if re.search(r'\bcourt\b|nadra|\bcda\b|iesco|ptcl|post office|ministry|embassy|consulate|police station|tehsil office|municipal|union council|wapda|sngpl|passport office|excise|secretariat|directorate|rescue 1122|fire station|election commission|railway station|airport|district council|deputy commissioner|assistant commissioner|commissioner office|government office|govt office|sarkari daftar',n): return 'Govt/Courts/Utilities'
    # source-domain hints for branch records whose names are brands
    if not edu:
        if any(d in src for d in ['ogra.org.pk','psopk.com','shell.com','attockpetroleum','hascol']): return 'Hotels/Food/Retail/Fuel-Auto'
        if any(d in src for d in ['ihra','health','hospital','pharmacy']): return 'Hospitals/Labs/Pharmacies'
        if any(d in src for d in ['nadra.gov.pk','cda.gov.pk','iesco.com.pk','ptcl.com.pk','pakistanpost.gov.pk']): return 'Govt/Courts/Utilities'
    return 'Colleges & Institutes'
