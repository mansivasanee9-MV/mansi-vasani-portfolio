"""All editable website content. Change text here, then run:  python3 tools/build.py"""

SITE_URL = ""  # e.g. "https://mansivasani.vercel.app" (no trailing slash). Enables canonical, sitemap, share image.
SHOW_PLACEHOLDERS = True  # False hides the unfinished "add your details" blocks on case studies.

ME = {
    "name": "Mansi Vasani",
    "title": "UI/UX Designer",
    "email": "mansivasanee9@gmail.com",
    "city": "Ahmedabad, India",
    "linkedin": "https://www.linkedin.com/in/mansi-vasani-402b32309/",
    "phone": "+91 81411 37890",
    "whatsapp_text": "Hi Mansi, I saw your portfolio and would like to talk.",
    "behance": "https://www.behance.net/mansivasani1",
    "figma": "https://www.figma.com/proto/MRvIEMHTdzDRW9P9nHlJZE/ALL-FIGMA?node-id=4-3677&t=37BANZYRoSo1GCX2-1&scaling=scale-down-width&content-scaling=fixed&page-id=0%3A1",
    "intro": "I design websites, mobile apps, SaaS dashboards and Shopify stores that are clear to use and good to look at. Currently designing at Peanut Square LLP in Ahmedabad.",
}

CATEGORIES = [("fashion", "Fashion & jewellery"), ("beauty", "Beauty & wellness"),
              ("sport", "Sport & celebrations"), ("business", "Business & industry")]

SKILLS = [
    ("Figma", "My main workspace for UI, components, auto layout and animated prototypes.", "figma"),
    ("Wireframing & Prototyping", "Rough flows first, then clickable prototypes that can be tried before development.", "wire"),
    ("Web & Mobile App Design", "Responsive websites and app screens that feel consistent on every device.", "devices"),
    ("SaaS & Dashboard Design", "Dense information arranged so the next action is easy to find.", "chart"),
    ("Shopify Design", "Storefronts, product pages and carts designed around how people shop.", "bag"),
    ("Landing Page Design", "Focused pages with a clear message and one obvious next step.", "page"),
    ("Canva & Photoshop", "Banners, image editing and campaign graphics.", "image"),
]
# Availability card in the Contact section. Set AVAILABILITY = None to hide it.
AVAILABILITY = ("Open to new opportunities", "Freelance projects and design collaborations")

# Filter buttons above the projects, in display order. Keys that match a category or a project "types" entry.
FILTERS = [("all", "All Projects"), ("website", "Website UI"), ("mobile", "Mobile App UI"), ("fashion", "Fashion & jewellery"),
           ("saas", "SaaS & Dashboard UI"), ("beauty", "Beauty & wellness"), ("sport", "Sport & celebrations"), ("business", "Business & industry")]

# Projects that open straight in Figma (no case study page). "slug" names the image in assets/mockups/.
APPS = [
    {"name": "Mobile App UI", "kind": "Mobile app", "cat": "mobile", "slug": "mobile-app-ui",
     "alt": "Express Gratitude mobile app screen shown on a smartphone",
     "summary": "Mobile app interface design. Open the Figma file to explore the screens.",
     "figma": "https://www.figma.com/design/anekz6EipJcQmVNysDggsA/FIGMA?node-id=79-103&t=zqabsM6RgNMeFz9k-1"},
    {"name": "SaaS & Dashboard UI", "kind": "SaaS dashboard", "cat": "saas", "slug": "saas-dashboard-ui",
     "alt": "HRMS dashboard shown on a desktop monitor",
     "summary": "SaaS dashboard interface design. Open the Figma file to explore the screens.",
     "figma": "https://www.figma.com/design/anekz6EipJcQmVNysDggsA/FIGMA?node-id=1-2&t=x5NA50h49wAuZJIH-1"},
]

# Shown under a filter that has no projects yet.
PENDING = {
}

# Skills shown in the scrolling strip under the home section.
STRIP = ["UI/UX Design", "Website & Responsive Design", "Wireframing", "Prototyping", "Figma Animation",
         "SaaS Dashboard Design", "Mobile Application Design", "Social Media Post"]

ALSO = ["Responsive design", "Figma animation", "Banners", "Social media posts", "Reel editing"]

EXPERIENCE = [
    {"role": "UI/UX Designer", "company": "Peanut Square LLP", "dates": "August 2026 – Present",
     "points": ["Designing intuitive and user-centric interfaces for SaaS products, websites, and mobile applications.",
                "Creating wireframes, high-fidelity UI designs, and interactive prototypes in Figma.",
                "Designing dashboards, CRM, ERP, and HRMS platforms.",
                "Improving existing interfaces for better usability and user experience.",
                "Creating responsive layouts, design systems, and reusable UI components.",
                "Collaborating with developers to ensure seamless design implementation."]},
    {"role": "Junior UI/UX Designer", "company": "Aumento Infoway Pvt. Ltd.", "dates": "July 2024 – July 2026",
     "points": ["Designed responsive websites, Shopify stores, landing pages, and mobile applications.",
                "Created wireframes, user flows, and interactive prototypes.",
                "Developed visually appealing and user-friendly interface designs.",
                "Maintained design consistency across multiple devices and platforms.",
                "Worked with Figma, Adobe Photoshop, and Canva.",
                "Collaborated with team members to meet project and client requirements."]},
]

# Descriptions are based on each brand's public website or listings. Check them, and add your own role and results.
PROJECTS = [
 dict(slug="all-that-dori", name="All That Dori", url="https://allthatdori.com/", cat="fashion", kind="Jewellery store", motif="jewel",
      bg="#3B1F36", paper="#FBF3EA", accent="#D9A441",
      summary="A Dubai-based handmade jewellery brand that gives heritage-inspired pieces a modern twist.",
      offers=["Earrings, necklaces, bangles, rings and anklets", "Gold-plated, pure silver and antique coin finishes", "Gift sets and gift cards"],
      pages=["Collection banners", "Category tiles", "Video browsing", "Best sellers", "Customer reviews", "Founder story"],
      challenge="A large catalogue spread across types, finishes, stones and occasions needs to stay easy to browse, while still feeling handmade and personal.",
      focus=[("Several ways in", "Shoppers can start from a category, a finish, a stone or a gifting budget."),
             ("Trust at the point of choice", "Reviews, videos, warranty and exchange policy answer doubts before checkout."),
             ("Craft as part of the product", "The founder story and blog give the pieces context.")]),
 dict(slug="mzuri-cosmetics", name="Mzuri Cosmetics", url="https://mzuricosmetics.com/", cat="beauty", kind="Beauty store", motif="jars",
      bg="#7A3E24", paper="#FFF4E8", accent="#E9B66F",
      summary="Body, hair and bath care, including shea body butters and African black soap washes.",
      offers=["Body butters, lotions and oils", "Shampoos, conditioners and black soap body wash", "Bath tools and value bundles"],
      pages=["Body care", "Hair care", "Bath tools", "Bundles"],
      challenge="Many products differ mainly by ingredient and scent, so shoppers need a quick way to compare them and build a routine.",
      focus=[("Ingredients up front", "Naming the base and scent clearly makes variants easy to tell apart."),
             ("Routines over single items", "Bundles help customers pick products that belong together."),
             ("Clear stock states", "Sold-out items should be obvious without blocking the rest of the range.")]),
 dict(slug="traditional-shaving", name="Traditional Shaving", url="https://traditionalshaving.co.uk/", cat="beauty", kind="Grooming store", motif="razor",
      bg="#10302B", paper="#F2F1E9", accent="#C7A45A",
      summary="A UK shop for wet shaving and grooming: creams, soaps, badger brushes, safety razors and aftercare.",
      offers=["Shaving creams, soaps, brushes, razors and blades", "Fragrance, hair, skin and beard care", "Gift sets and subscriptions"],
      pages=["Shop by category", "Build your own gift box", "Build your own bundle", "Subscribe & save", "Gift sets", "Reviews"],
      challenge="A deep catalogue with many established brands has to feel simple to someone buying their first safety razor.",
      focus=[("Guided building", "Gift box and bundle builders turn many choices into a few clear steps."),
             ("Repeat purchase", "Subscriptions suit blades and creams that run out."),
             ("Visible reassurance", "Delivery threshold, returns and shop ratings sit close to the buying decision.")]),
 dict(slug="cable-labels", name="Cable Labels UK", url="https://cablelabels.uk/", cat="business", kind="B2B print shop", motif="tags",
      bg="#123A6B", paper="#F1F6FF", accent="#FFC83D",
      summary="Specialist printers of custom cable labels, markers and tags.",
      offers=["Tie-on polyurethane cable labels", "Printed heat shrink markers", "PVC tags in a range of colours"],
      pages=["Tie-on labels", "Heat shrink markers", "PVC tags", "Sample packs"],
      challenge="Technical buyers need to match material, size and print to a job without having to call and ask.",
      focus=[("Compare by use", "Organising by application helps buyers find the right label type."),
             ("Specifications that scan", "Sizes, materials and ratios read best in a consistent layout."),
             ("Try before ordering", "Sample packs lower the risk of a first custom order.")]),
 dict(slug="guardian-baseball", name="Guardian Baseball", url="https://guardianbaseball.com/", cat="sport", kind="Sports store", motif="ball",
      bg="#111827", paper="#F5F6F8", accent="#E5484D",
      summary="Baseball and softball equipment, from bats and sliding mitts to protective gear, cleats and bags.",
      offers=["Bats, gloves and sliding mitts", "Elbow guards, leg guards and protective gear", "Footwear, bags and apparel"],
      pages=["Product slider", "Top picks by players", "New colours", "Bat promotions", "Tips & tricks", "FAQ"],
      challenge="Players and parents shop fast, often on a phone, and need to find the right gear and trust it will fit and arrive.",
      focus=[("Energy with order", "Bold promotions work when the category routes stay calm and predictable."),
             ("Social proof", "Top picks and five-star reviews help undecided buyers."),
             ("Questions answered early", "Tracking, returns, shipping and warranty are covered in an FAQ.")]),
 dict(slug="agribin", name="Agribin", url="https://agribin.com.au/", cat="business", kind="Manufacturer website", motif="silo",
      bg="#23401F", paper="#F5F5EA", accent="#F2A93B",
      summary="Field bins for grain and fertiliser, made in Cowra, New South Wales.",
      offers=["Fertiliser bins and road-train bins", "Compact semi bins", "Grain lick feeders for livestock"],
      pages=["Product slider", "Product summaries", "Reasons to choose", "Dealers", "Videos", "Contact form"],
      challenge="Large equipment is bought after careful comparison, so the site has to explain each model and lead to an enquiry or dealer.",
      focus=[("Models side by side", "Consistent summaries make capacity and purpose easy to compare."),
             ("Proof from the field", "Testimonials and videos show the bins at work."),
             ("A clear next step", "Dealer listings and a contact form sit within easy reach.")]),
 dict(slug="orangeburps", name="Orangeburps", url="https://orangeburps.com/", cat="beauty", kind="Supplement brand", motif="caps",
      bg="#C4500F", paper="#FFF6EC", accent="#FFD166",
      summary="A dietary supplement brand selling D-limonene softgels made with orange peel extract.",
      offers=["D-limonene softgels", "Multi-bottle packs"],
      pages=["Product", "Pack options", "Customer reviews"],
      challenge="A focused supplement range depends on one page explaining the product plainly and making pack choice easy.",
      focus=[("One product, one story", "A single narrative can lead from what it is to how to buy."),
             ("Easy pack comparison", "Showing pack sizes together makes the choice quick."),
             ("Careful claims", "Health products need measured wording and visible product details.")]),
 dict(slug="style-cheat", name="Style Cheat", url="https://stylecheat.com/", cat="fashion", kind="Fashion store", motif="dress",
      bg="#4A1420", paper="#FFF1F0", accent="#F4A7B0",
      summary="A UK womenswear brand with trend-led dresses, co-ords and occasion outfits.",
      offers=["Dresses from mini to evening styles", "Tops, trousers, knitwear and co-ords", "Shoes and accessories"],
      pages=["Dresses", "Occasion edits", "Co-ords", "Accessories", "About"],
      challenge="Shoppers often arrive with an event in mind, so browsing by occasion matters as much as browsing by garment.",
      focus=[("Shop the occasion", "Wedding, party, races and holiday routes shorten the search."),
             ("Imagery leads", "Large, consistent product photography carries the page."),
             ("Fast filtering", "Colour, length and neckline help narrow a wide dress range.")]),
 dict(slug="shopy-studio", name="Shopy Studio", url="https://shopystudio.com/", cat="business", kind="Shopify services", motif="blocks",
      bg="#2B1C70", paper="#F4F2FF", accent="#7CE0C3",
      summary="Shopify design and development services with ready-made sections, bundles, cart drawers and landing pages.",
      offers=["Custom sections and bundle layouts", "Landing and advertorial pages", "Cart drawers and email templates"],
      pages=["Services", "Highlights", "How it works", "Landing page showcase", "FAQ", "Contact form"],
      challenge="A service with a very large library of options has to show breadth without overwhelming a store owner.",
      focus=[("Show, then explain", "Layout previews let visitors judge quality at a glance."),
             ("A visible process", "Plan, design, develop, deploy and test sets expectations."),
             ("Mobile first", "Previews of mobile components reflect how stores are mostly browsed.")]),
 dict(slug="asta-resort", name="Asta Resort", url="https://astaresort.com/", cat="fashion", kind="Resortwear store", motif="sun",
      bg="#0F4C5C", paper="#FFF8EE", accent="#F6B26B",
      summary="Women's resortwear and occasion clothing, including hand-beaded pieces and hand-crocheted bags.",
      offers=["Dresses, sets, tops and skirts", "Swimwear, cover-ups and knitwear", "Bridal and occasion edits"],
      pages=["New arrivals", "Resort collection", "Bridal shop", "Occasion wear", "Instagram styling", "NYC store"],
      challenge="An editorial, collection-led brand needs to keep its mood while still getting people to products quickly.",
      focus=[("Collections as stories", "Named releases give shoppers a reason to return."),
             ("Detail on show", "Beading and crochet need room for close-up imagery."),
             ("Online and in person", "The New York store sits alongside the online shop.")]),
 dict(slug="hochzeitsheld", name="Hochzeitsheld", url="https://hochzeitsheld.de/", cat="sport", kind="Wedding shop (German)", motif="rings",
      bg="#2F3B52", paper="#FBF7F4", accent="#E7B7A3",
      summary="A German shop for wedding decorations, games and gifts.",
      offers=["Soap bubbles, car ribbons and fans", "Photo task cards and table cards", "Bridal accessories and couple gifts"],
      pages=["Bestsellers", "Category tiles", "Founder story", "Product video", "Reviews", "FAQ"],
      challenge="Couples planning a wedding are short on time and want to find affordable, reliable extras without stress.",
      focus=[("Three clear categories", "Ceremony, celebration and bridal accessories keep navigation simple."),
             ("A human start-up", "The founder story explains why the shop exists."),
             ("Calm reassurance", "Delivery times, returns and support are answered in the FAQ.")]),
 dict(slug="two-sisters-the-label", name="Two Sisters The Label", url="https://www.twosistersthelabel.com/", cat="fashion", kind="Fashion label", motif="two",
      bg="#5B4636", paper="#FAF6F0", accent="#D8C3A5",
      summary="An Australian womenswear label spanning dresses, sets, wedding pieces and accessories.",
      offers=["Mini, midi and maxi dresses", "Bridal, bridesmaid and guest outfits", "Jewellery, shoes and hair accessories"],
      pages=["Campaign slideshow", "New arrivals", "Most loved", "Customer reviews", "Category tiles", "Sale"],
      challenge="A broad range with frequent drops needs clear routes for new, loved, wedding and budget shoppers.",
      focus=[("Two quick carousels", "New arrivals and most loved serve returning and first-time visitors."),
             ("Wedding as a destination", "A dedicated area groups bridal, bridesmaid and guest looks."),
             ("Price-led browsing", "Sale routes by price help shoppers on a budget.")]),
]
