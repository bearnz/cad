"""Where to buy each material, and what it cost, for MATERIALS.md.

Checked on the retailers' websites on 6 December 2026, with no store chosen,
so these are the prices each site shows nationally. They change, and a store
or a trade account may price differently.

- Bunnings shows prices without a store, so most options are from there.
- Mitre 10 shows some prices without a store and hides others.
- PlaceMakers shows fixings' prices, but timber is "POA" until you choose a
  store.
- Carters shows its catalogue only to trade account holders. Ask a branch for
  an estimate.

TIMBER is keyed by what build.py buys ("90x45", ...). Give `per_m` (price per
metre, any stock length) or `lengths` ({stock length in mm: price}) for timber
sold only in some lengths, which build.py then packs the cuts into.
`estimate` marks a price that wasn't found and is a guess.

FIXINGS is keyed by the ids in build.py's fixings list. `price` is per pack of
`pack` pieces (nails come by weight: `pack` is about how many, from the nail's
steel volume). Without a quantity, one pack is priced.
"""

CHECKED = "6 December 2026"

BUNNINGS = "https://www.bunnings.co.nz"
MITRE10 = "https://www.mitre10.co.nz"
PLACEMAKERS = "https://www.placemakers.co.nz"

TIMBER = {
    "90x90": {
        "retailer": "Bunnings",
        "product": "88 x 88mm SG8 H4 KD Premium Timber Post",
        "url": f"{BUNNINGS}/88-x-88mm-x-3-0m-sg8-h4-kd-premium-timber-post_p8423175",
        "lengths": {1800: 54.96, 3000: 91.58},
        "others": "No 88x88 SG8 posts with a price at Mitre 10; PlaceMakers POA.",
        "note": "Sold in 1.8 and 3.0 m, special order. 88 mm, where the model has 90.",
    },
    "90x45": {
        "retailer": "Bunnings",
        "product": "90 x 45mm SG8 H3.2 KD Treated Radiata Timber Framing",
        "url": f"{BUNNINGS}/search/products?q=90%20x%2045mm%20SG8%20H3.2%20KD",
        "per_m": 10.26,
        "others": "Mitre 10 $10.51/m (Radiata SG8 H3.2 Dry 100 x 50mm). PlaceMakers POA, in 3.6 to 6.0 m.",
    },
    "140x45": {
        "retailer": "Bunnings",
        "product": "140 x 45mm SG8 H3.2 KD Treated Radiata Timber Framing",
        "url": f"{BUNNINGS}/140-x-45mm-sg8-h3-2-kd-treated-radiata-timber-framing-6m_p0616343",
        "per_m": 16.48,
        "others": "Bunnings green (wet) $11.82/m, which shrinks as it dries.",
    },
    "75x25": {
        "retailer": "PlaceMakers",
        "product": "Radiata Rough Sawn Merch Grade Timber H3.2 CCA Treated 75 x 25mm",
        "url": f"{PLACEMAKERS}/online/search?q=75%20x%2025%20H3.2",
        "per_m": 3.90,
        "estimate": True,
        "others": "None at Bunnings, and Mitre 10's search found none.",
        "note": "POA online. The price is a guess: Bunnings' 150x25 H3.2 palings are $3.90/m. "
                "Merchant grade, where MBIE allows SG6 at least: ask.",
    },
    "190x45": {
        "retailer": "Bunnings",
        "product": "190 x 45mm SG8 H3.2 KD Treated Radiata Timber Framing",
        "url": f"{BUNNINGS}/190-x-45mm-sg8-h3-2-kd-treated-radiata-timber-framing-6m_p0616565",
        "per_m": 21.89,
        "others": "Bunnings green 4.8 m $18.02/m.",
    },
    "90x30 decking, cut down its length": {
        "retailer": "Mitre 10",
        "product": "bbi Kwila Crown Profile Decking",
        "url": f"{MITRE10}/shop/search?q=hardwood%20decking",
        "per_m": 22.69,
        "others": "Other hardwood decking at Mitre 10 needs a store for a price.",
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
        "retailer": "Bunnings",
        "product": "Zenith M16 x 50 x 50 x 3mm 316 Stainless Steel Square Washer",
        "url": f"{BUNNINGS}/zenith-m16-x-50-x-50-x-3mm-316-stainless-steel-square-washer_p0251321",
        "pack": 1, "price": 3.76,
        "others": "Bunnings M12 x 50 x 3mm galvanised square washer $0.82.",
        "note": "No stainless M12 size found, so the hole is loose on the bolt. "
                "The galvanised M12 ones fit, but aren't stainless.",
    },
    "spax": {
        "retailer": "PlaceMakers",
        "product": "SPAX Delta-Seal Washer Head Screw 10 x 200mm",
        "url": f"{PLACEMAKERS}/online/fastenings-general-hardware/fastenings/wood-screws/washer-head/"
               "delta-seal-washer-head-screw-10-x-200mm/p/4524646",
        "pack": 25, "price": 156.92,
        "others": "PlaceMakers singles $7.04 each; SPAX A4/316 stainless 10 x 200 countersunk $18.55 each. "
                  "Mitre 10 sells SPAX washer heads too.",
        "note": "T50 drive. Coated, not stainless: ask SPAX which screw their sheet means.",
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
