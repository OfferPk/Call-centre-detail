"""Business Scraper named-category classifier (Batch 73).

Chief hukm 2026-12-22: "Jo data jiss cheez ka fetch ho usi ka name BANA k
category our us ka allag section page developed kro."
Every kind of record gets its own named category + side-menu page +
dashboard card (computed). "General Businesses & Services" is ONLY the
remainder that matches nothing. Non-matching records must never fall back
into Colleges & Institutes (education needs a positive education signal).
Zero deletion: reclassification only moves records between shards.
Future fetch rule: decide the named category/page FIRST, then fetch into it.
"""
import re

GENERAL = "General Businesses & Services"
CATS = ["Call Centres","Schools","Colleges & Institutes","Universities",
 "Hospitals & Clinics","Labs & Diagnostics","Pharmacies & Chemists",
 "Banks","Finance & Exchange","Insurance",
 "Govt Offices","Courts","Utilities","Police Stations","Police Offices (IG/DIG/DPO)",
 "Hotels","Food & Restaurants","Retail & Shops","Fuel & Auto","Bike Spare Parts Shops",
 "Travel & Transport","Rent a Car","Car Spare Parts Shops","Car Workshops & Mechanics",
 "Marriage Halls & Banquets","Mobile & Electronics Shops","Grocery & Supermarkets",
 "Bakeries & Sweets","Furniture Shops","Hardware & Building Material","Tyre & Battery Shops",
 "Salons & Beauty Parlours","Printing & Photocopy Shops","Courier & Cargo Offices","Driving Schools",
 "Telecom & Internet","IT & Software",
 "NGOs & Welfare","Real Estate & Construction","Media & Entertainment",
 "Sports & Fitness",
 "Agriculture, Livestock & Poultry",
 "Automobile Showrooms",
 "Building Materials",
 "Butcher & Poultry",
 "Dry Cleaners",
 "Electrical & Solar",
 "Factories & Manufacturing",
 "Fruits & Vegetables",
 "Hardware & Sanitary",
 "Lawyers & Law Firms",
 "Oil Change & Car Wash",
 "Paint",
 "Printing & Packaging",
 "Real Estate Dealers",
 "Security Agencies",
 "Seeds & Pesticides",
 "Stationery & Books",
 "Steel & Foundry",
 "Tailoring",
 "Tiles & Marble",
 "Travel Agents",
 "Veterinary",
 "Warehouses & Logistics",
 "Wholesale & Distribution",
 "Post Offices",
 "Flour Mills",
 "Cotton Ginning Factories",
 "Customs Clearing Agents",
 "Rice Mills & Exporters",
 "Freight Forwarders",
 "Surgical Instruments Manufacturers",
 GENERAL]
FILES = {"Call Centres":"data/call-centres.json","Schools":"data/schools.json",
 "Colleges & Institutes":"data/colleges.json","Universities":"data/universities.json",
 "Hospitals & Clinics":"data/hospitals.json","Labs & Diagnostics":"data/labs.json",
 "Pharmacies & Chemists":"data/pharmacies.json","Banks":"data/banks.json",
 "Finance & Exchange":"data/finance.json","Insurance":"data/insurance.json",
 "Govt Offices":"data/govt.json","Police Stations":"data/police-stations.json","Police Offices (IG/DIG/DPO)":"data/police-offices.json","Courts":"data/courts.json","Utilities":"data/utilities.json",
 "Hotels":"data/hotels.json","Food & Restaurants":"data/food.json",
 "Retail & Shops":"data/retail.json","Fuel & Auto":"data/fuel-auto.json","Bike Spare Parts Shops":"data/bike-spare-parts.json",
 "Travel & Transport":"data/travel.json","Rent a Car":"data/rent-a-car.json",
 "Car Spare Parts Shops":"data/car-spare-parts.json","Car Workshops & Mechanics":"data/car-workshops.json",
 "Marriage Halls & Banquets":"data/marriage-halls.json","Mobile & Electronics Shops":"data/mobile-electronics.json",
 "Grocery & Supermarkets":"data/grocery.json","Bakeries & Sweets":"data/bakeries.json","Furniture Shops":"data/furniture.json",
 "Hardware & Building Material":"data/hardware.json","Tyre & Battery Shops":"data/tyre-battery.json",
 "Salons & Beauty Parlours":"data/salons.json","Printing & Photocopy Shops":"data/printing.json",
 "Courier & Cargo Offices":"data/courier.json","Driving Schools":"data/driving-schools.json",
 "Telecom & Internet":"data/telecom.json",
 "IT & Software":"data/it-software.json","NGOs & Welfare":"data/ngo-welfare.json",
 "Real Estate & Construction":"data/real-estate.json",
 "Media & Entertainment":"data/media.json","Sports & Fitness":"data/sports.json",
 "Agriculture, Livestock & Poultry":"data/agriculture-livestock.json",
 "Automobile Showrooms":"data/automobile-showrooms.json",
 "Building Materials":"data/building-materials.json",
 "Butcher & Poultry":"data/butcher-poultry.json",
 "Dry Cleaners":"data/dry-cleaners.json",
 "Electrical & Solar":"data/electrical-solar.json",
 "Factories & Manufacturing":"data/factories-manufacturing.json",
 "Fruits & Vegetables":"data/fruits-vegetables.json",
 "Hardware & Sanitary":"data/hardware-sanitary.json",
 "Lawyers & Law Firms":"data/lawyers-law-firms.json",
 "Oil Change & Car Wash":"data/oil-change-car-wash.json",
 "Paint":"data/paint.json",
 "Printing & Packaging":"data/printing-packaging.json",
 "Real Estate Dealers":"data/real-estate-dealers.json",
 "Security Agencies":"data/security-agencies.json",
 "Seeds & Pesticides":"data/seeds-pesticides.json",
 "Stationery & Books":"data/stationery-books.json",
 "Steel & Foundry":"data/steel-foundry.json",
 "Tailoring":"data/tailoring.json",
 "Tiles & Marble":"data/tiles-marble.json",
 "Travel Agents":"data/travel-agents.json",
 "Veterinary":"data/veterinary.json",
 "Warehouses & Logistics":"data/warehouses-logistics.json",
 "Wholesale & Distribution":"data/wholesale-distribution.json",
 "Post Offices":"data/post-offices.json",
 "Flour Mills":"data/flour-mills.json",
 "Cotton Ginning Factories":"data/cotton-ginning.json",
 "Customs Clearing Agents":"data/customs-clearing-agents.json",
 "Rice Mills & Exporters":"data/rice-mills.json",
 "Freight Forwarders":"data/freight-forwarders.json",
 "Surgical Instruments Manufacturers":"data/surgical-instruments.json",
 GENERAL:"data/general-businesses.json"}

EDU = re.compile(r'college|institute|academy|\bschool|universit|polytechnic|tevta|navttc|training|seminary|madrasa|education|lyceum|learning|studies|montessori|grammar|convent|technical|vocational|skill|coaching|faculty|jamia|darul|hifz|quran|chartered account|\bacca\b|ielts|language cent|computer cent|it training|\bpreps\b|\bkips\b|school of|college of')
PHARM = re.compile(r'pharmacy|chemist|medical store|pharma|dispensary')
LAB = re.compile(r'diagnostic|laborator|\blabs?\b|pathology|radiology|blood bank|blood cent|testing cent|collection cent|citilab|chughtai|shaukat khanum lab')
HOSP = re.compile(r'hospital|clinic|health cent|family welfare|medical cent|medical complex|ambulance|dental|eye cent|cardiac|physiotherapy|rehabilitation cent|vaccination|immunization|maternity|nursing home|optical|optician|hearing aid|surgical|healthcare|wellness cent|skin cent|hair transplant|fertility|\bivf\b|trauma cent|burn cent|cancer cent|diabetes cent|heart cent|kidney cent|\bbhu\b|\bmch\b|dialysis|transplant|vasectomy')
INS = re.compile(r'insurance|takaful|assurance|efu life|state life|jubilee life')
BANK = re.compile(r'\bbank\b|bankislami|banking|\bubl\b|\bhbl\b|\bmcb\b|\babl\b')
FIN = re.compile(r'microfinance|exchange|securities|broker|leasing|modaraba|easypaisa|jazzcash|finance|financial|investment|asset management|capital management|mutual fund|pension|credit union|forex|currency|money transfer|remittance|fintech|\bsecp\b|akhuwat|nrsp|sahulat|sadapay|nayapay|capitals|ferguson|ford rhodes|chartered accountant')
POLICEOFF = re.compile(r'inspector general of police|central police office|regional police officer|city police officer|district police officer|\bigp?\b.*(office|pso|pro)|personal staff officer to the ig|public relations officer.*police|\bdig\b|\bssp\b|\bsp\b.*(city|saddar|rural|soan|industrial area|operations|investigation|headquarters)|police headquarters|police lines headquarters|national police bureau|motorway police headquarters|traffic police headquarters|\brpo\b|\bcpo\b.*(office|rawalpindi|punjab)|\bdpo\b')
POLICE = re.compile(r'police station|police post|khidmat markaz|tahaffuz markaz|\bthana\b|women police|railway police')
COURT = re.compile(r'\bcourt\b|tribunal|judicial|magistrate|ombudsman')
UTIL = re.compile(r'iesco|wapda|sngpl|ptcl|water supply|sewerage|\bwasa\b|rwasa|electric supply|power distribution|gas distribution|utility|telecommunication authority|\bpta\b|\bogra\b|nepra|pemra|pakistan post|post office')
GOVT = re.compile(r'nadra|\bcda\b|ministry|embassy|consulate|consular|police|tehsil|municipal|metropolitan corporation|union council|passport|excise|secretariat|directorate|rescue 1122|fire station|election commission|railway|airport|district council|deputy commissioner|assistant commissioner|commissioner office|government|\bgovt\b|sarkari|authority\b|commission\b|council\b|board of|department of|district office|revenue|land record|registrar|environmental protection|environment protection|safe cities|development authority|food authority|drug regulatory|treasury|accountant general|customs|\bfbr\b|tax office|income tax|sales tax|provincial assembly|national assembly|senate|parliament|prime minister|governor house|chief minister|district health|district education|agriculture|forest office|wildlife|fisheries|livestock|veterinary|arts council|public library|registry|survey of pakistan|bureau of|arazi record|market committee|programme headquarters|program headquarters')
HOTEL = re.compile(r'hotel|lodge|resort|guest house|marquee|banquet|wedding hall|event lawn')
FOOD = re.compile(r'restaurant|cafe|bakery|bakers|bakeshop|pizza|burger|\bkfc\b|cheezious|subway|optp|chaaye|khana|foods?\b|biryani|bbq|karahi|chai|coffee|juice|ice cream|sweets|mithai|savour|layers|bunny|gourmet|charcoal|nando|xander|fri chiks|sabroso|second cup|esajee|tehzeeb|rahat|bread|dairy|meat shop|chicken shop')
CARSPARE = re.compile(r'car spare|auto spare|car parts|auto parts')
WORKSHOP = re.compile(r'car workshop|auto workshop|motor workshop|\bmechanic\b|\bmechanics\b|denting|painting workshop|car ac|auto electrician')
MARRIAGE = re.compile(r'marriage hall|banquet|marquee|wedding hall|event lawn|shadi hall')
MOBILESHOP = re.compile(r'mobile shop|mobile store|electronics shop|mobile centre|mobile center|cellular')
GROCERY = re.compile(r'grocery|supermarket|cash and carry|cash & carry|departmental store|hypermarket')
BAKERY = re.compile(r'baker|bakeshop|sweets|mithai|confection')
FURNITURE = re.compile(r'furniture|sofa|bedding|mattress')
HARDWARE = re.compile(r'hardware|sanitary|building material|paint shop|tiles|marble|\bcement\b|steel trader|iron store')
TYRE = re.compile(r'tyre|tire|battery shop|batteries')
SALON = re.compile(r'\bsalon\b|beauty parlour|beauty parlor|\bbarber\b')
PRINTING = re.compile(r'printing|photocopy|\bprinters\b')
COURIER = re.compile(r'\bcourier\b|cargo (office|service|services|centre|center|terminal|point)|leopards|\btcs\b|fastex')
DRIVING = re.compile(r'driving school|driving institute|institute of driving|driving training')
BIKE = re.compile(r'motorcycle|\bbike\b|\bbikes\b|spare parts shop')
FUELAUTO = re.compile(r'petrol|filling station|fill stn|\bcng\b|\blpg\b|fuel|gas station|oil depot|lubricant|\bauto\b|motor|tyre|tire|showroom|car dealer|workshop|service station|car care|car wash|battery shop|petroleum|yadea|chery|electric bikes')
RENTCAR = re.compile(r'rent a car|rent-a-car|car rental|rentacar|car hire|rentals?\b.*\bcar\b|\bcar\b.*rentals?')
TRAVEL = re.compile(r'travel|tour|airline|airways|terminal|bus station|bus stand|transport|logistics|courier|\btcs\b|\bdhl\b|leopards|cargo|freight|movers|rent a car|booking office|express cent|car rental|avis|air services')
TELECOM = re.compile(r'zong|jazz|telenor|ufone|telecom|broadband|fiber|fibre|nayatel|internet service|mobile network|sim franchise|cybernet|stormfiber|transworld')
IT = re.compile(r'technologies|software|systems limited|digital solutions|it services|it solutions|web development|app development|data cent|cloud|pakwheels|techone|incubator|systems\b.*\b(limited|pvt)')
NGO = re.compile(r'welfare|foundation|trust\b|ngo|charity|orphan|edhi|saylani|relief|humanitarian|association|society\b|federation|chamber of commerce|langarkhana|zakat|donation')
REAL = re.compile(r'real estate|property|housing society|developers|builders|construction|architect|interior design|estate agency')
MEDIA = re.compile(r'television|\btv\b|radio|news|media|newspaper|magazine|film|production house|cinema|joyland|entertainment')
SPORTS = re.compile(r'sport|cricket|football|stadium|\bgym\b|fitness|gymkhana|safari club|\bclub\b')
RETAIL = re.compile(r'supermarket|hypermarket|shopping|grocery|retail|\bstore\b|\bstores\b|\bshop\b|\bmart\b|\bmall\b|boutique|fashion|garments|shoes|footwear|stylo|ndure|electronics|haier|furniture|jewell|diamond|\bgold\b|watch|optics|camera|bookshop|book store|stationery|\btoy\b|gift|cosmetic|beauty|salon|\bspa\b|general store|departmental|wholesale|distributor|traders|trading|foam|inverter|solar|generator|air condition|refrigeration|home appliance|sanitary|hardware|\bpaint\b|tiles|marble|\bcement\b|printing|\bpress\b|photocopy|photography|studio|decoration|catering|security services|cleaning|laundry|dry clean|tailor|franchise|cash and carry|dealer|khaadi|outfitters|limelight|insignia|borjan|imtiaz|inverex|dawlance|gul ahmed|ideas by')

def classify(x):
    n = x['name'].lower(); src = x.get('source', '').lower()
    # Batch 107 named categories: strong name signal wins so existing records
    # move to their named category (zero deletion). Exclusions keep combos
    # (rent-a-car+driving, salon academy, mobile+photocopy, restaurant) put.
    if DRIVING.search(n) and 'rent a car' not in n: return 'Driving Schools'
    if COURIER.search(n) and 'restaurant' not in n and 'lounge' not in n: return 'Courier & Cargo Offices'
    if SALON.search(n) and 'academy' not in n and 'training institute' not in n: return 'Salons & Beauty Parlours'
    if PRINTING.search(n) and 'mobile' not in n and not re.search(r'\b(college|institute|university|school)\b',n) and 'printing inks' not in n and 'printing ink' not in n: return 'Printing & Photocopy Shops'
    if x.get('category') in CATS: return x['category']
    if x.get('category')=='Police Offices': return 'Police Offices (IG/DIG/DPO)'
    if x.get('category') == 'School': return 'Schools'
    if x.get('category') == 'University': return 'Universities'
    if COURT.search(n): return 'Courts'
    if BANK.search(n) and 'branch' in n and 'bank road' not in n: return 'Banks'
    if EDU.search(n): return 'Colleges & Institutes'
    if PHARM.search(n): return 'Pharmacies & Chemists'
    if LAB.search(n): return 'Labs & Diagnostics'
    if HOSP.search(n): return 'Hospitals & Clinics'
    if INS.search(n): return 'Insurance'
    if BANK.search(n) and 'bank road' not in n and 'sunny bank' not in n: return 'Banks'
    if FIN.search(n): return 'Finance & Exchange'
    if POLICEOFF.search(n) and 'foundation' not in n and 'hospital' not in n and 'school' not in n and 'college' not in n: return 'Police Offices (IG/DIG/DPO)'
    if POLICE.search(n): return 'Police Stations'
    if UTIL.search(n): return 'Utilities'
    if MARRIAGE.search(n): return 'Marriage Halls & Banquets'
    if GROCERY.search(n): return 'Grocery & Supermarkets'
    if MOBILESHOP.search(n): return 'Mobile & Electronics Shops'
    if CARSPARE.search(n) and 'bike' not in n and 'motorcycle' not in n: return 'Car Spare Parts Shops'
    if BAKERY.search(n): return 'Bakeries & Sweets'
    if TYRE.search(n) and 'motorcycle' not in n and 'bike' not in n: return 'Tyre & Battery Shops'
    if FURNITURE.search(n): return 'Furniture Shops'
    if HARDWARE.search(n): return 'Hardware & Building Material'
    if BIKE.search(n): return 'Bike Spare Parts Shops'
    if WORKSHOP.search(n) and 'motorcycle' not in n and 'bike' not in n: return 'Car Workshops & Mechanics'
    if RENTCAR.search(n): return 'Rent a Car'
    if GOVT.search(n): return 'Govt Offices'
    if HOTEL.search(n): return 'Hotels'
    if FOOD.search(n): return 'Food & Restaurants'
    if FUELAUTO.search(n): return 'Fuel & Auto'
    if TRAVEL.search(n): return 'Travel & Transport'
    if TELECOM.search(n): return 'Telecom & Internet'
    if IT.search(n): return 'IT & Software'
    if NGO.search(n): return 'NGOs & Welfare'
    if REAL.search(n): return 'Real Estate & Construction'
    if MEDIA.search(n): return 'Media & Entertainment'
    if SPORTS.search(n): return 'Sports & Fitness'
    if RETAIL.search(n): return 'Retail & Shops'
    if any(d in src for d in ['ogra.org.pk','psopk.com','shell.com','attockpetroleum','hascol','suzuki','toyota','honda','kia','hyundai']): return 'Fuel & Auto'
    if any(d in src for d in ['ihra','hospital','pharmacy','drap.gov']): return 'Hospitals & Clinics'
    if any(d in src for d in ['.gov.pk','nadra','iesco','ptcl','pakistanpost','mofa']): return 'Govt Offices'
    if any(d in src for d in ['fbise','peira','hec.gov','navttc','tevta','bise']): return 'Colleges & Institutes'
    return GENERAL
