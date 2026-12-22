# Business Scraper — Offline App

Ek hi file ki offline app: Pakistan ke call centres / BPOs, schools, colleges
aur universities ki list — naam, phone, address aur status — bina internet ke
Android phone par check karein.

Repo ka naam purana (Call-centre-detail) hi hai taake GitHub Pages link
https://offerpk.github.io/Call-centre-detail/ na tootay; app ke andar naam
Business Scraper hai.

## Files

- `index.html` — poori app, data ke saath (single file, ~1.4 MB). Phone par
  download kar ke browser mein kholein — internet ki zaroorat nahi.

## Data

### Named categories (22 Dec 2026, Batch 73)

Chief ka qaida: jo data jiss cheez ka fetch ho, usi ke naam ki category aur
usi ka alag side-menu page banta hai. Dashboard card aur menu count data se
khud gin kar aata hai. "General Businesses & Services" sirf woh bacha hua
data hai jo kisi category se match na ho — ghair-taleemi record kabhi
Colleges mein nahi jata. Aayenda fetch se pehle category/page tay hoga.

Kul **20,894** record, **29** categories:

- Call Centres: **4,380**
- Schools: **5,763**
- Colleges & Institutes: **3,542**
- Universities: **92**
- Hospitals & Clinics: **552**
- Labs & Diagnostics: **314**
- Pharmacies & Chemists: **197**
- Banks: **1,210**
- Finance & Exchange: **282**
- Insurance: **78**
- Govt Offices: **1,016**
- Courts: **55**
- Utilities: **274**
- Police Stations: **89**
- Police Offices (IG/DIG/DPO): **24**
- Hotels: **117**
- Food & Restaurants: **302**
- Retail & Shops: **664**
- Fuel & Auto: **490**
- Bike Spare Parts Shops: **42**
- Travel & Transport: **240**
- Rent a Car: **44**
- Telecom & Internet: **99**
- IT & Software: **25**
- NGOs & Welfare: **128**
- Real Estate & Construction: **4**
- Media & Entertainment: **14**
- Sports & Fitness: **60**
- General Businesses & Services: **797**

- Police Stations / Police Offices aur Rent a Car: pehle Islamabad/Rawalpindi,
  phir sooba ba sooba / sheher ba sheher (per-city collector files, integrator
  hi code/merge karega). Emergency mein 15 dial karein.
- Baqi Lahore/Karachi expansion Chief ke hukm par HOLD hai.
- Har record ke saath source link aur fetch date; duplicate check har batch par
- Sirf public number — zaati mobile kabhi nahi (Bike/Rent a Car mein sirf woh
  business number jo shop/company ne khud public kiya ho)

## Card ke rang

- 🔴 **Laal — RED FLAG:** scam-pattern campaign ya SECP par register nahi
- 🟡 **Peela — YELLOW:** solar / energy campaign
- 🟢 **Hara — REGISTERED:** SECP par registered (CUIN ke saath)
- ⚪ **Grey — NOT CHECKED:** SECP status abhi check nahi hua

Note: SECP registration ka matlab "clean" nahi — agar campaign RED hai to
card laal hi rahega.

## Features

- تحقیقی مضمون: فرخ اسلم اور ٹچ اسٹون کی کہانی — feed card par tap karein,
  pura mazmoon app ke andar offline parhein (11 hisay + zaraye, 18 source
  link, ghair sabit baaton par saaf nishan)
- Dashboard: total, registered, not registered, RED, Yellow, not checked, sheher
- Sheher ke hisaab se list (Islamabad, Rawalpindi, Lahore, Multan, Karachi…)
- Filters: City, Area, Tier, SECP status
- Search: naam, phone (0333 ya +92 dono chalte hain), location, status
- Card par tap karein to poori history: campaign/grounds, SECP notes, CUIN,
  website, Google Maps link; phone par tap kar ke direct call

## Rebuild

`~/workspace/nccia-poster/build_call_centres_app.py` — latest
`call-centres-registration-check-4359.xlsx` se `index.html` dobara banata hai.
