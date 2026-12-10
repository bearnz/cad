"""Where to buy each material, and what it cost, for MATERIALS.md.

Checked on the retailers' websites from 6 to 11 December 2026. Most are the
prices each site shows with no store chosen. They change, and a store or a
trade account may price differently.

- Bunnings shows prices without a store, so most options are from there.
- Mitre 10 shows some prices without a store and hides others.
- PlaceMakers shows fixings' prices, but timber is "POA" until you choose a
  store. Its timber prices here are from its STORE store, chosen on 11 December 2026 as
  a typical Auckland branch; others may differ.
- Carters shows its catalogue only to trade account holders. Ask a branch for
  an estimate.

TIMBER is keyed by what build.py buys ("90x45", ...). Give `per_m` (price per
metre, any stock length) or `lengths` ({stock length in mm: price}) for timber
sold only in some lengths, which build.py then packs the cuts into.
`estimate` marks a price that wasn't found and is a guess.

TOOLS is the README's tools list, by task: one option each (`url` None for
something you make or don't have a source for, `price` None if not found).
`power` marks the power tools, totalled on their own.

FIXINGS is keyed by the ids in build.py's fixings list. `price` is per pack of
`pack` pieces (nails come by weight: `pack` is about how many, from the nail's
steel volume). Without a quantity, one pack is priced.
"""

CHECKED = "6 to 11 December 2026"
STORE = "Mt Wellington (Auckland)"  # the PlaceMakers store its timber prices are from

BUNNINGS = "https://www.bunnings.co.nz"
MITRE10 = "https://www.mitre10.co.nz"
PLACEMAKERS = "https://www.placemakers.co.nz"

TIMBER = {
    "90x90": {
        "retailer": "Bunnings",
        "product": "88 x 88mm SG8 H4 KD Premium Timber Post",
        "url": f"{BUNNINGS}/88-x-88mm-x-3-0m-sg8-h4-kd-premium-timber-post_p8423175",
        "lengths": {1800: 54.96, 3000: 91.58},
        "others": "No 88x88 SG8 posts with a price at Mitre 10. PlaceMakers Mt Wellington: none in SG8; "
                  "Prolam 88x88 H4 glulam landscaping post $130.79 for 3.0 m.",
        "note": "Sold in 1.8 and 3.0 m, special order. 88 mm, where the model has 90.",
    },
    "90x45": {
        "retailer": "Bunnings",
        "product": "90 x 45mm SG8 H3.2 KD Treated Radiata Timber Framing",
        "url": f"{BUNNINGS}/search/products?q=90%20x%2045mm%20SG8%20H3.2%20KD",
        "per_m": 10.26,
        "others": "Mitre 10 $10.51/m (Radiata SG8 H3.2 Dry 100 x 50mm). PlaceMakers Mt Wellington $11.87/m, "
                  "or $10.37/m wet.",
    },
    "140x45": {
        "retailer": "Bunnings",
        "product": "140 x 45mm SG8 H3.2 KD Treated Radiata Timber Framing",
        "url": f"{BUNNINGS}/140-x-45mm-sg8-h3-2-kd-treated-radiata-timber-framing-6m_p0616343",
        "per_m": 16.48,
        "others": "Bunnings green (wet) $11.82/m, which shrinks as it dries. PlaceMakers Mt Wellington "
                  "$19.38/m, or $13.77/m wet.",
    },
    "75x25": {
        "retailer": "PlaceMakers",
        "product": "Radiata Rough Sawn Merch Grade Timber H3.2 CCA Treated 75 x 25mm",
        "url": f"{PLACEMAKERS}/online/timber-plywood/non-structural-timber-all-grades/nst-merch-boxing-battens/"
               "nst-merch-treated-wet/radiata-rough-sawn-merch-grade-timber-h32-cca-treated-75-x-25mm/p/1354703",
        "per_m": 3.50,
        "others": "None at Bunnings, and Mitre 10's search found none.",
        "note": "At PlaceMakers Mt Wellington, in stock, 11 December 2026. Non-structural merchant grade, "
                "sold wet, where MBIE allows SG6 at least: ask.",
    },
    "190x45": {
        "retailer": "Bunnings",
        "product": "190 x 45mm SG8 H3.2 KD Treated Radiata Timber Framing",
        "url": f"{BUNNINGS}/190-x-45mm-sg8-h3-2-kd-treated-radiata-timber-framing-6m_p0616565",
        "per_m": 21.89,
        "others": "Bunnings green 4.8 m $18.02/m. PlaceMakers Mt Wellington $27.72/m, or $18.39/m wet.",
    },
    "90x30 decking, cut down its length": {
        "retailer": "Mitre 10",
        "product": "bbi Kwila Crown Profile Decking",
        "url": f"{MITRE10}/shop/search?q=hardwood%20decking",
        "per_m": 22.69,
        "others": "Other hardwood decking at Mitre 10 needs a store for a price. PlaceMakers Mt Wellington: "
                  "kwila 90 x 19mm $10.28/m, and other hardwoods 19 to 22 mm thick.",
        "note": "Size not listed. Most hardwood decking is 19 mm thick, and the deck's boards are "
                "about 30: measure them, and match the species.",
    },
}

FIXINGS = {
    "bolt": {
        "retailer": "Bunnings",
        "product": "Zenith M12 x 220mm 316 Stainless Steel Hex Head Bolt And Nut",
        "url": f"{BUNNINGS}/zenith-m12-x-220mm-316-stainless-steel-hex-head-bolt-and-nut_p0244020",
        "pack": 1, "price": 7.82,
        "others": "Bunnings M12 x 1 m stainless threaded rod $20.27, and nuts $1.25 each.",
        "note": "10 mm longer than needed. Comes with its nut.",
    },
    "nut": {"included": "Comes with the bolt."},
    "washer": {
        "retailer": "PlaceMakers",
        "product": "ECKO Square Washer SS Stainless Steel T316 grade M12 50mm",
        "url": f"{PLACEMAKERS}/online/fastenings-general-hardware/fastenings/bolts-nut/square-washers/"
               "square-washer-ss-stainless-steel-t316-grade-m12-50mm-sold-as-per-each-washer/p/4500692",
        "pack": 1, "price": 4.14,
        "others": "Bunnings has stainless only in M16 (Zenith 50 x 50 x 3mm, $3.76), loose on an M12 bolt, "
                  "and galvanised M12 at $0.82.",
        "note": "50 x 3 mm, part WSQA4M12503-1. Price seen 11 December 2026.",
    },
    "spax": {
        "retailer": "PlaceMakers",
        "product": "SPAX A4/316 Countersunk Screw 10 x 200mm Full Thread Single Sell",
        "url": f"{PLACEMAKERS}/online/fastenings-general-hardware/fastenings/wood-screws/washer-head/"
               "a4316-countersunk-screw-10-x-200mm-full-thread-single-sell/p/4525331",
        "pack": 1, "price": 18.55,
        "others": "PlaceMakers box $909.35, quantity not shown.",
        "note": "SPAX part 1208001002000, the screw sheet No. 4 lists. T50 drive. Price seen 11 December 2026.",
    },
    "clamp": {
        "retailer": "Mitre 10",
        "product": "SPAX Timber Construction Washer Head Screws D: 10mm, L: 180mm (Delta-Seal)",
        "url": f"{MITRE10}/shop/spax-timber-construction-washer-head-screws-d-10mm-l-180mm/p/341757",
        "pack": 25, "price": 106.00,
        "others": "PlaceMakers $143.76 a box of the same screw.",
        "note": "Temporary: sheet No. 4 clamps the plies with one while the A4 screws go in, then takes "
                "it out. Each can be reused a couple of times. Price seen 11 December 2026.",
    },
    "nail100": {
        "retailer": "PlaceMakers",
        "product": "ECKO Nail Stainless Steel T316 Jolt Head Annular Grooved 100 x 4.00mm 2kg",
        "url": f"{PLACEMAKERS}/online/search?q=stainless%20steel%20jolt%20head%20nails",
        "pack": 200, "price": 108.46,
        "others": "Mitre 10 $129 for the same 2 kg box. Bunnings had none.",
        "note": "4.0 mm, the nearest stainless size to MBIE's 3.75.",
    },
    "nail60": {
        "retailer": "PlaceMakers",
        "product": "ECKO Nail Stainless Steel T316 Jolt Head Annular Grooved 60 x 3.15mm 500g",
        "url": f"{PLACEMAKERS}/online/search?q=stainless%20steel%20jolt%20head%20nails",
        "pack": 135, "price": 33.98,
        "others": "Mitre 10 $38.48 for the same 500 g box.",
    },
    "trim": {
        "retailer": "Bunnings",
        "product": "Buildex 12G x 65mm Hardwood 304 Stainless Steel Decking Screws - 50 pack",
        "url": f"{BUNNINGS}/buildex-12g-x-65mm-hardwood-304-stainless-steel-decking-screws-50-pack_p1206403",
        "pack": 50, "price": 32.45,
        "note": "A guess at a suitable screw: the fixing isn't decided.",
    },
    "filler": {
        "retailer": "Bunnings",
        "product": "Buildex 12G x 65mm Hardwood 304 Stainless Steel Decking Screws - 50 pack",
        "url": f"{BUNNINGS}/buildex-12g-x-65mm-hardwood-304-stainless-steel-decking-screws-50-pack_p1206403",
        "pack": 50, "price": 32.45,
        "note": "A guess at a suitable screw: the fixing isn't decided.",
    },
}

EXTRAS = [
    {
        "item": "Preservative for cut ends",
        "retailer": "Bunnings",
        "product": "Metalex 500ml Clear Timber Preserve",
        "url": f"{BUNNINGS}/metalex-500ml-clear-timber-preserve-44504_p0709381",
        "price": 36.92,
        "note": "Check it suits the treated timber you buy.",
    },
]

TOOLS = [
    ("Measuring and marking", [
        {"tool": "Tape measure, 8 m", "product": "Stanley 8m Tape Measure",
         "url": f"{BUNNINGS}/stanley-8m-tape-measure_p0680705", "price": 11.98, "others": "Craftright 8m $2.98"},
        {"tool": "Speed square", "product": "Alf Tools 1 Way Square Speed Square 170mm (special order)",
         "url": f"{BUNNINGS}/alf-tools-1-way-square-speed-square-170mm_p0424963", "price": 21.95,
         "others": "Crescent Lufkin 150mm folding $42.90"},
        {"tool": "Combination square", "product": "Craftright 300mm Combination Square",
         "url": f"{BUNNINGS}/craftright-300mm-combination-square_p0919682", "price": 11.98, "others": "Trojan 300mm $20.48"},
        {"tool": "Level, 1200 mm", "product": "Stanley 1200mm High Impact ABS Resin Spirit Level",
         "url": f"{BUNNINGS}/stanley-1200mm-high-impact-abs-resin-spirit-level_p5660383", "price": 26.50,
         "others": "Stabila Type 96 1200mm $147.50"},
        {"tool": "Post level", "product": "Empire Post and Pipe Level",
         "url": f"{BUNNINGS}/empire-post-and-pipe-level_p5663817", "price": 14.99},
        {"tool": "String line", "product": "Trojan 100m Brickline Pink",
         "url": f"{BUNNINGS}/trojan-100m-brickline-pink_p0777815", "price": 10.98},
        {"tool": "Guide for SPAX's 15 degree pilot holes", "product": "SPAX Boundary Joist Pre-Drill Guide 15 Degree",
         "url": f"{PLACEMAKERS}/online/fastenings-general-hardware/fastenings/wood-screws/washer-head/"
                "boundary-joist-pre-drill-guide-15-degree/p/4524824", "price": 131.23,
         "others": "Sheet No. 4 says to use it. By hand instead: Bunnings Trojan 250mm sliding bevel $19.98. "
                   "Seen 11 December"},
        {"tool": "Spacer block for the paling gaps", "product": "An offcut, cut to 90 mm", "url": None, "price": 0},
    ]),
    ("Cutting", [
        {"tool": "Sliding mitre saw, for the cap's mitres",
         "product": "Ozito 2100W 254mm Double Bevel Sliding Mitre Saw SCMS-2125",
         "url": f"{BUNNINGS}/ozito-2100w-254mm-10-corded-double-bevel-sliding-mitre-saw-scms-2125_p6290588",
         "price": 299, "power": True,
         "others": "Bunnings: Ryobi 2000W 254mm $430. Mitre 10: Black+Decker 1500W 216mm slide $269, Tooline $349"},
        {"tool": "Circular saw", "product": "Ryobi 1500W 184mm Corded Circular Saw",
         "url": f"{BUNNINGS}/ryobi-1500w-184mm-corded-circular-saw_p0013549", "price": 99, "power": True,
         "others": "Mitre 10: Stanley 1650W 190mm $99.99"},
        {"tool": "Oscillating multi-tool, for the trim cuts",
         "product": "Ryobi 18V ONE+ Multi-Tool, skin only (uses the drill kit's battery)",
         "url": f"{BUNNINGS}/ryobi-18v-one-multi-tool-skin-only_p1024308", "price": 99, "power": True,
         "others": "Mitre 10: Black+Decker 300W corded $79"},
        {"tool": "Chisels", "product": "Craftright Wood Chisel Set, 3 piece",
         "url": f"{BUNNINGS}/craftright-wood-chisel-set-3-piece_p0985355", "price": 16.95},
        {"tool": "Handsaw", "product": "Bahco 550mm 7TPI Handsaw",
         "url": f"{BUNNINGS}/bahco-550mm-7tpi-handsaw_p0445162", "price": 16.18, "others": "Irwin 550mm Jack $22.99"},
    ]),
    ("Drilling and driving", [
        {"tool": "Drill and impact driver", "product": "Ryobi 18V ONE+ Hammer Drill & Impact Driver Kit (in store only)",
         "url": f"{BUNNINGS}/ryobi-18v-one-hammer-drill-impact-driver-kit_p0539752", "price": 209, "power": True,
         "others": "Mitre 10: Stanley V20 2-piece kit $213, DeWALT 18V XR 2-piece $299"},
        {"tool": "Auger bit for the M12 bolts", "product": "Diablo 13 x 445mm Auger Bit",
         "url": f"{BUNNINGS}/diablo-13-x-445mm-auger-bit_p0356847", "price": 54.87,
         "others": "Diablo 12 x 445mm $52.38; Sutton 500 x 13mm $83.34. Ask the engineer the hole size"},
        {"tool": "T50 bit for the SPAX screws", "product": "SPAX T-Star Plus Driver Bit T-50 35mm Single",
         "url": f"{PLACEMAKERS}/online/tools/power-tool-accessories/screwdriver-bits/driver-bits/"
                "t-star-plus-driver-bit-t-50-35mm-single/p/4524711", "price": 14.73, "others": "Seen 11 December"},
        {"tool": "Drill for SPAX's pilot holes, 6 mm and at least 150 mm deep",
         "product": "SPAX Boundary Joist Drill Bit 6 x 250mm HSS-G",
         "url": f"{PLACEMAKERS}/online/fastenings-general-hardware/fastenings/wood-screws/washer-head/"
                "boundary-joist-drill-bit-6-x-250mm-hss-g/p/4524825", "price": 127.67,
         "others": "Bunnings had no 6 mm wood bit that long. Seen 11 December"},
        {"tool": "Pilot drill bits", "product": "Frost 13 Piece Metric HSS Drill Bit Set",
         "url": f"{BUNNINGS}/frost-drill-bit-set-13-pc-metric-hss-92256_p0138452", "price": 19.73},
        {"tool": "Countersink", "product": "Ryobi 4-Piece Countersink Drill Bit Set",
         "url": f"{BUNNINGS}/ryobi-4-piece-countersink-drill-bit-set_p0525187", "price": 12.99},
    ]),
    ("Fastening", [
        {"tool": "Claw hammer", "product": "Craftright 20oz Solid Claw Hammer",
         "url": f"{BUNNINGS}/craftright-20oz-solid-claw-hammer_p0095320", "price": 9.98, "others": "Estwing 20oz $83.65"},
        {"tool": "Nail punch", "product": "Trojan 3 Piece Nail Punch Set",
         "url": f"{BUNNINGS}/trojan-3-piece-nail-punch-set_p0423026", "price": 12.98},
        {"tool": "Spanner for the M12 nuts", "product": "Trojan 19mm Combination Spanner",
         "url": f"{BUNNINGS}/trojan-19mm-combination-spanner_p0715529", "price": 11.98,
         "others": "Kincrome 55 piece 1/2\" metric socket set $170.95. M12 nuts may be 18 mm: check the nuts first"},
        {"tool": "Clamps, 600 mm, two", "product": "Trojan 600 x 120mm F Clamp, two at $27.98",
         "url": f"{BUNNINGS}/trojan-600-x-120mm-f-clamp_p0319703", "price": 55.96,
         "others": "IRWIN Pro 600mm $53 each; Craftright 600mm quick-action pair $22.98"},
        {"tool": "Props to hold posts plumb", "product": "Offcuts", "url": None, "price": 0},
    ]),
    ("Taking apart", [
        {"tool": "Flat pry bar", "product": "Kango 380mm Flat Pry Bar",
         "url": f"{BUNNINGS}/kango-380mm-flat-pry-bar_p0553621", "price": 33.99},
        {"tool": "Nail puller", "product": "Craftright 30cm Bear Claw Nail Puller",
         "url": f"{BUNNINGS}/craftright-30cm-bear-claw-nail-puller_p5610004", "price": 18.98},
    ]),
    ("Site and safety", [
        {"tool": "Sawhorses", "product": "Craftright Folding Saw Horse, 2 pack",
         "url": f"{BUNNINGS}/craftright-folding-saw-horse-2-pack_p5828526", "price": 49,
         "others": "ToughBuilt folding $57.88 each"},
        {"tool": "Head torch", "product": "Energizer 250lm Headlamp HDL10",
         "url": f"{BUNNINGS}/energizer-250lm-headlamp-hdl10_p0535733", "price": 25.89},
        {"tool": "Knee pads", "product": "Saxon Knee Pads", "url": f"{BUNNINGS}/saxon-knee-pads_p0721381", "price": 9.28},
        {"tool": "Safety glasses", "product": "Bolle Safety Swift Clear Lens Safety Glasses",
         "url": f"{BUNNINGS}/boll-safety-blue-temples-clear-lens-swift-safety-glasses_p0866014", "price": 5.90},
        {"tool": "Hearing protection", "product": "Citeco Folding Earmuffs",
         "url": f"{BUNNINGS}/citeco-folding-earmuffs_p0423456", "price": 20.98},
        {"tool": "Gloves", "product": "Citeco Cut and Impact Resistant Work Gloves",
         "url": f"{BUNNINGS}/citeco-large-grey-cut-and-impact-resistant-work-gloves_p1079269", "price": 21},
        {"tool": "P2 masks, for treated timber dust", "product": "3M Builders P2 Respirator, 3 pack",
         "url": f"{BUNNINGS}/3m-builders-p2-respirator-3-pack_p0278436", "price": 13.99},
    ]),
]
