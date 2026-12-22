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

### Taleemi idaray (22 Dec 2026)

- **15864** idaray — Schools **5763**, Colleges **10009**, Universities **92**
- Islamabad **7554**, Rawalpindi (ضلع) **8310** (filhal sirf ye do sheher)
- Har record ke saath source link aur fetch date; duplicate check
  (naam+shehar+phone) har batch par chalta hai
- Sources: HEC, FDE, FBISE, Punjab government, idaron ki apni websites,
  public directories. Sirf idaray ka public number — zaati mobile kabhi nahi.

### Call centres (26 Nov 2026)

- **4,380** centres, **50** sheher (data se gini hui tadaad; purani README
  mein 4,359 likha tha jo purana tha)
- SECP status: **351 registered**, **573 not registered**, 62 ambiguous,
  3,373 abhi check nahi hue
- Tier: **319 RED**, **19 YELLOW**, baqi normal (—)
- Islamabad: 552 centres — 551 SECP-checked (199 registered, 318 not registered,
  34 ambiguous)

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
