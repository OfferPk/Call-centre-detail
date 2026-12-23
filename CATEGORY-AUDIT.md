# Master Directory Audit — Business Scraper (2026-12-23, v20261223-1400)

Chief ka hukm: 107 nayi category zabardasti nahi — maujooda 42 categories ke andar
subcategory tay karo; asal masla idara, phone, pata aur rasta dhoondna hai.

## Hisaab (exact)
- Categories pehle: 42 · Nayi top-level categories: 0 (zabardasti nahi banayi) · Kul: 42
- Subcategory labels tay: 141, 23 parent categories ke andar. Chip sirf wahi dikhta hai
  jis mein record hon; khaali subcategory bhari hui kabhi nahi kahi gayi.
- Record pehle: 37,207 · Candidates: 3,692 · Accepted naye: 3,624 · Rejected: 68
  (weak source 51, phone+shehar duplicate 17) · Record baad: 40,831 (majmooa 100%)
- Hadaf 100,000, baqi 59,169. Call Centres 4,380 barqarar, zero deletion.
- Naye record phone walay 1,871, pata walay 2,364. Har record par source + fetched date.
- Validator: OK total=40831 cc=4380 noncc=36451 duplicates=0 personal_mobiles=0
  source_missing=0 classifier=consistent

## Backup / migration
- Migration se pehle backup manifest: workspace/business-scraper/data/backup-pre-master-37207-manifest.json
  (47 JSON files, size + SHA-256, 42 category counts, version v20261223-1300).
- Subcategory computed hai: record ke naam se parent-category rule, ya naye record par
  explicit `subcategory` field. Database reset nahi, puranay naam/ID/category barqarar,
  koi record delete/overwrite nahi hua.

## Chief ki 107 fehrist ka faisla
- Government/Public Services (NADRA, Passport, Excise, FBR, Land Record, Union Council,
  Municipal, Development Authority, Cantonment, Registrar, Anti-Corruption/FIA/NAB,
  Ombudsman, Election, BISP, EOBI, Food Authority, Environment, Agriculture): sab
  Govt Offices / Courts / Police Offices ki subcategory — nayi category nahi.
- Bijli/Gas/Paani/Post/PTA: Utilities ki subcategory (Bijli/DISCO 627, Gas 247, Post 197,
  Paani/WASA 26, PTA 8). ISP/Telecom franchise: Telecom & Internet subcategory.
- Emergency (Rescue 1122, Fire, Civil Defence, Ambulance, Blood Bank, Traffic Police,
  Driving License, Vehicle Registration): Govt Offices / Hospitals / Labs / Police
  Offices ki subcategory.
- Healthcare (Dental, Eye, Maternity, Physio, Mental, Veterinary, Imaging, Medical
  Equipment): Hospitals & Clinics / Labs / Pharmacies ki subcategory.
- Transport (Railway, Bus Terminal, RTA, Airport, Travel Agency, Cargo): Travel &
  Transport subcategory; Courier aur Rent a Car aur Driving Schools pehle se alag category.
- Professional (Real Estate, Construction, Architect, Lawyer, Accountant, Software, IT,
  Web, Digital Marketing, Security, Recruitment, Consultant, NGO): maujooda category /
  General Businesses ki subcategory.
- Shops/Repair (Mobile, Computer, Electronics, Appliance Repair, Solar, Electrician,
  Plumber, AC, Car/Motorcycle Workshop, Tyre Battery, Auto Parts, Hardware, Furniture,
  Wholesale, Agricultural Machinery): maujooda shop categories / Retail / General ki subcategory.
- Finance (ATM, Microfinance, Money Transfer, Leasing, Investment, Accounting, Insurance):
  Finance & Exchange / Banks / Insurance ki subcategory.
- Nahi banayi gayi aur wajah: koi bhi 107 item aisi nahi mili jo maujooda 42 mein
  subcategory se saaf na banti ho; nayi top-level sirf tab banegi jab record itnay hon
  ke alag page ka faida ho (jaisay pehle Salon/Printing/Courier/Driving banay thay).

## Search / filter / rasta
- Bara search tamam 42 categories: naam, sheher, pata, phone (0 aur 92 dono shaklein),
  category, subcategory aur Urdu/Roman alias (thana/تھانہ, hospital/ہسپتال, bijli/بجلی,
  gas, pani, NADRA/نادرا, passport, rescue, adalat, gaari, dukaan, mistri, purzay,
  shadi, dental, ankh, wakil, tractor).
- Har category page: subcategory chips ginti ke saath, sheher filter usi category ke
  tamam shehron se (nationwide category mein sirf Islamabad/Rawalpindi nahi),
  phone-only, address-only, andar search, 30 card fi safha.
- Har card: subcategory badge, sheher, pata ya "Address nahi hai", phone ya
  "Phone nahi hai", Call/WhatsApp, 🧭 Rasta / راستہ (directions link), 📋 Pata copy.
- Dark/light contrast barqarar, offline file mein bhi yahi sab.

## Category aur subcategory ginti (kul 40,831 = 100%)
| Category | Record | Subcategory ginti |
|---|---:|---|
| Call Centres | 4,380 | — |
| Schools | 5,817 | Private School 3,205, Govt School 2,035, Montessori / Early Years 158, Madrasa / Seminary 6 |
| Colleges & Institutes | 3,539 | College 1,192, Institute 581, Technical / Vocational 146, Computer / IT Training 119, Academy / Coaching 107, Language / IELTS 93, Accountant / Tax Consultant 1 |
| Universities | 92 | — |
| Hospitals & Clinics | 680 | Dental 79, Maternity / Mother & Child 71, Eye 30, Blood Bank / Collection 26, Veterinary / Animal 24, Ambulance 21, Mental Health 19, Physiotherapy 12, Dialysis / Kidney 7, Cardiac / Heart 7, Blood Bank 3, Imaging / MRI / CT 1 |
| Labs & Diagnostics | 321 | Diagnostic Lab 125, Blood Bank / Collection 33, Imaging / MRI / CT 11 |
| Pharmacies & Chemists | 263 | Pharmacy / Medical Store 190, Dispensary 52, Medical Equipment 9 |
| Banks | 1,210 | Bank Branch 1,178 |
| Finance & Exchange | 315 | Exchange / Forex 139, Investment / Brokerage 51, Leasing / Modaraba 12, Money Transfer / Remittance 12, ATM 9, Microfinance 2, Accountant / Tax Consultant 2, Accountant / Audit 1 |
| Insurance | 87 | — |
| Govt Offices | 1,823 | BISP / Social Welfare 481, Union Council 173, Rescue 1122 118, Civil Defence / Disaster 89, Excise & Taxation 75, Development Authority 68, NADRA 39, Fire Brigade 34, Agriculture / Livestock / Irrigation 31, FBR / Tax 26, Registrar / Registry 24, Land Record / Revenue 23, Local Govt / Municipal 20, Railway 18, Airport 11, Passport Office 9, Traffic Police 7, Election Commission 7, Food Authority 6, Environment 5, Cantonment 4, Anti-Corruption / FIA / NAB 3, Ombudsman / Human Rights 3, EOBI / Social Security 3, NAB 1 |
| Police Stations | 2,382 | Thana / Police Station 2,079, PERA / Enforcement 188, Excise Police 15, Women Police 1 |
| Police Offices (IG/DIG/DPO) | 1,383 | IG / DIG / DPO Office 226, Traffic Police 94, Driving License 93, Airport / ASF 33, Anti-Corruption 30, FIA 27, Railway Police 10, NAB 9, Motorway Police 2 |
| Courts | 79 | Court 35, Ombudsman 28, Tribunal 12 |
| Utilities | 1,138 | Bijli / DISCO 627, Gas / SNGPL / SSGC 247, Pakistan Post 197, Paani / WASA 26, Mobile Network / Franchise 10, PTA / Telecom Authority 8 |
| Hotels | 1,313 | Hotel 992, Resort / Lodge 104, Guest House 98 |
| Food & Restaurants | 1,272 | Restaurant 315, Fast Food 221, Cafe / Coffee 147, Juice / Ice Cream 6 |
| Retail & Shops | 662 | Electronics / Appliance 72, Jewellery 62, Clothing / Fashion 23, Wholesale 15, Computer / Laptop 15, Agricultural Machinery 15, Security Company 6, Solar 4, Solar / Inverter 2, Optical 2, Home Appliance Repair 2, AC / Refrigeration 2 |
| Fuel & Auto | 489 | Petrol Pump 350, Showroom / Dealer 43, CNG / LPG 19, Car Wash / Care 8 |
| Bike Spare Parts Shops | 5,563 | — |
| Travel & Transport | 446 | Travel Agency 111, Bus Terminal / Stand 109, Railway 81, RTA / Transport Authority 49, Airport 30, Cargo / Logistics 12, Airport / Airline 7 |
| Rent a Car | 2,522 | — |
| Car Spare Parts Shops | 551 | — |
| Car Workshops & Mechanics | 461 | — |
| Marriage Halls & Banquets | 503 | — |
| Mobile & Electronics Shops | 571 | Mobile Shop 220, Electronics 140, Computer / Laptop 20, Repair 4 |
| Grocery & Supermarkets | 542 | — |
| Bakeries & Sweets | 242 | Accountant / Tax Consultant 1 |
| Furniture Shops | 162 | — |
| Hardware & Building Material | 198 | Electrician / Plumber 1 |
| Tyre & Battery Shops | 213 | — |
| Salons & Beauty Parlours | 67 | — |
| Printing & Photocopy Shops | 37 | — |
| Courier & Cargo Offices | 127 | — |
| Driving Schools | 60 | — |
| Telecom & Internet | 100 | Mobile Network / Franchise 87, ISP / Fiber Internet 5, Security Company 1 |
| IT & Software | 63 | Software House 45, Security Company 1 |
| NGOs & Welfare | 130 | Chamber / Association 60, Welfare / Foundation 59, Zakat / Donation 3, Orphan / Shelter 2, EOBI / Social Security 1, Security Company 1 |
| Real Estate & Construction | 21 | Architect / Engineering 17, Construction / Builders 3, Property Dealer 1 |
| Media & Entertainment | 14 | — |
| Sports & Fitness | 60 | — |
| General Businesses & Services | 933 | Lawyer / Law Firm 16, Security Company 14, Accountant / Tax Consultant 13, Electrician / Plumber 9, Recruitment / HR 7, Consultant 4, Solar 4, AC / Refrigeration 4, Home Appliance Repair 3 |
