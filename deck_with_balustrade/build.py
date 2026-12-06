"""Deck with balustrade: the deck and balustrade models together, with the
bolts that fix each post to the deck framing.

Run with FreeCAD's own Python (from the repo root):
    "C:\\Program Files\\FreeCAD 1.1\\bin\\FreeCADCmd.exe" deck_with_balustrade/build.py

Builds both models from their own scripts (deck/build.py and the "balustrade"
variant of balustrade/build.py), so a change to either shows up here. Writes
out/deck_with_balustrade.FCStd, .step and _fixings.csv, and the materials
list to buy as MATERIALS.md next to this script. Prints each post's bolt
positions, the timber to buy and the checks, and exits 1 if any check fails. A check that
depends on joist positions nobody has measured yet prints TODO, not FAIL.

Each post gets two M12 through-bolts, through the post and the outer framing
behind it, as in MBIE's Guidance on Barrier Design (March 2012), Figure 4.8.
The nut and inside washer need room on the deck side of the framing, so each
bolt pair sits as near the middle of its post as it can while clearing the
joists and the other bolts.

The deck's edge trim is cut away at each post, so the post sits flat against
the outside joist.
"""

import csv
import importlib.util
import math
import os
import sys

import FreeCAD as App
import Part

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)
from save_model import save


def load(name, path):
    """Import a design's build.py under its own name, without running its build."""
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bal = load("balustrade_build", "balustrade/build.py")
deck = load("deck_build", "deck/build.py")
prices = load("prices", "deck_with_balustrade/prices.py")

VARIANT = "balustrade"  # which balustrade variant to fit (see bal.VARIANTS)

# --- Post fixing: MBIE Guidance on Barrier Design (March 2012), Figure 4.8 --
BOLT_D = 12.0  # 2 x M12 bolts per post
BOLT_EDGE_IN_JOIST = 25.0  # each bolt centre this far from the top or bottom of the joist
WASHER, WASHER_T = 50.0, 3.0  # 50x50x3 washers under the head and the nut; don't countersink

# --- Not from the guide: placeholders to check --------------------------------
HEAD_H, NUT_H, NUT_DIA = 7.5, 10.8, 21.0  # M12 hex head and nut, approximate, for clearances
BOLT_TAIL = 2 * 1.75  # thread left past the nut: two pitches of M12 coarse
MIN_BOLT_EDGE_IN_POST = 30.0  # closest a bolt centre may come to the side of its post
CLEARANCE = 2.0  # least gap between a bolt's inside hardware and other joists or bolts
TRIM_CLEARANCE = 2.0  # gap each side of a post where the deck's edge trim is cut away

# --- Materials list ----------------------------------------------------------
# Nails from MBIE 4.2.7: per rail end (skewed), per post into the cap, and per
# paling into each rail
RAIL_NAILS, CAP_NAILS, PALING_NAILS = 4, 4, 3
# Stock lengths, 2.4 to 6.0 m in 0.6 m steps: PlaceMakers lists 90x45 in 3.6 to
# 6.0 m in these steps, and Bunnings posts in 1.8 and 3.0 m. Timber sold only in
# some lengths gives them in prices.py. Placeholders: the saw cut, and what
# comes off each end of a new length.
STOCK_LENGTHS = [2400 + 600 * i for i in range(7)]
KERF, END_TRIM = 3.0, 10.0
SPARES = {"Post": 1, "Paling": 4}  # extra pieces to buy, by member
MATERIALS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "MATERIALS.md")
NAMES = {"Post": "post", "Block": "corner block", "TopRail": "top rail", "BottomRail": "bottom rail",
         "Cap": "cap", "Paling": "paling", "New joist": "new joist", "New nog": "nog",
         "New filler": "filler strip"}

OUT_DIR = os.path.join(ROOT, "out")
JOINT_T = deck.EDGE_T  # thickness of the outer framing the bolts pass through
BOLT_Z = (deck.JOIST_TOP - BOLT_EDGE_IN_JOIST, deck.NEW_BOTTOM + BOLT_EDGE_IN_JOIST)
GRIP = bal.POST + JOINT_T + 2 * WASHER_T
BOLT_LEN = math.ceil((GRIP + NUT_H + BOLT_TAIL) / 10) * 10


class Run:
    """Map run space to model space, as in balustrade/build.py: `a` along the
    run, `c` across it (c < 0 outside the framing, c > 0 towards the deck)."""

    def __init__(self, along_x):
        self.along_x = along_x
        self.tag = "Long" if along_x else "Short"
        # The plies each run's posts are bolted through
        self.plies = "Boundary_Ply" if along_x else "Edge_Ply"

    def box(self, a0, a1, c0, c1, z0, z1):
        if self.along_x:
            return bal.box(a0, a1, c0, c1, z0, z1)
        return bal.box(c0, c1, a0, a1, z0, z1)

    def cyl(self, r, a, c0, c1, z):
        base = App.Vector(a, c0, z) if self.along_x else App.Vector(c0, a, z)
        axis = App.Vector(0, 1, 0) if self.along_x else App.Vector(1, 0, 0)
        return Part.makeCylinder(r, c1 - c0, base, axis)


def inside_envelopes(run, a, z):
    """Bounding boxes of a bolt's inside washer, nut and tail, for clearances."""
    c0 = JOINT_T
    washer = run.box(a - WASHER / 2, a + WASHER / 2, c0, c0 + WASHER_T, z - WASHER / 2, z + WASHER / 2).BoundBox
    nut = run.box(a - NUT_DIA / 2, a + NUT_DIA / 2, c0 + WASHER_T, c0 + WASHER_T + NUT_H + BOLT_TAIL,
                  z - NUT_DIA / 2, z + NUT_DIA / 2).BoundBox
    return [washer, nut]


def bolt(run, a, z):
    """One bolt, head outside the post and nut on the deck side, as one solid."""
    out, ins = -bal.POST, JOINT_T
    pieces = [
        run.cyl(NUT_DIA / 2, a, out - WASHER_T - HEAD_H, out - WASHER_T, z),  # head
        run.box(a - WASHER / 2, a + WASHER / 2, out - WASHER_T, out, z - WASHER / 2, z + WASHER / 2),
        run.box(a - WASHER / 2, a + WASHER / 2, ins, ins + WASHER_T, z - WASHER / 2, z + WASHER / 2),
        run.cyl(NUT_DIA / 2, a, ins + WASHER_T, ins + WASHER_T + NUT_H, z),  # nut
    ]
    shank = run.cyl(BOLT_D / 2, a, out - WASHER_T, ins + WASHER_T + NUT_H + BOLT_TAIL, z)
    return shank.fuse(pieces).removeSplitter()


def gap(b1, b2):
    """Gap between two bounding boxes: positive if apart, 0 touching, negative overlapping."""
    return max(b2.XMin - b1.XMax, b1.XMin - b2.XMax, b2.YMin - b1.YMax, b1.YMin - b2.YMax,
               b2.ZMin - b1.ZMax, b1.ZMin - b2.ZMax)


def clear(envelopes, framing, boards, placed):
    """Names of what the envelopes hit: framing and bolts within CLEARANCE, or
    an overlapped decking board (the washers can touch the boards' underside)."""
    hits = []
    for label, bb in framing:
        if any(gap(e, bb) < CLEARANCE - 1e-6 for e in envelopes):
            hits.append(label)
    for label, bb in boards:
        if any(gap(e, bb) < -1e-6 for e in envelopes):
            hits.append(label)
    for label, bb in placed:
        if any(gap(e, bb) < CLEARANCE - 1e-6 for e in envelopes):
            hits.append(label)
    return hits


def place_bolts(run, post, deck_bbs, placed):
    """Choose where along the post its bolt pair goes. Returns (a, blocked_by):
    the position nearest the post's centre whose inside hardware clears
    everything, or, failing that, the nearest that clears all but the joists
    between the edge joists, with the joists it hits. a is None if even that
    fails."""
    bb = post.BoundBox
    p0 = bb.XMin if run.along_x else bb.YMin
    centre = p0 + bal.POST / 2
    reach = bal.POST / 2 - MIN_BOLT_EDGE_IN_POST
    candidates = sorted((centre + d / 2 for d in range(-int(2 * reach), int(2 * reach) + 1)),
                        key=lambda a: abs(a - centre))
    framing = [(l, b) for l, b in deck_bbs if not l.startswith(("Decking", "Screw", run.plies))]
    boards = [(l, b) for l, b in deck_bbs if l.startswith("Decking")]

    def hits(a):
        return [h for z in BOLT_Z for h in clear(inside_envelopes(run, a, z), framing, boards, placed)]

    for a in candidates:
        if not hits(a):
            return a, []
    for a in candidates:
        blocked = hits(a)
        if all(h.startswith("Joist") for h in blocked):
            return a, sorted(set(blocked))
    return None, []


def overlaps(parts, allowed):
    """Pairs of parts that overlap by more than 1 mm^3, except allowed pairs."""
    found = []
    for i, (la, sa) in enumerate(parts):
        for lb, sb in parts[i + 1:]:
            if {la, lb} in allowed or gap(sa.BoundBox, sb.BoundBox) >= 0:
                continue
            v = sa.common(sb).Volume
            if v > 1.0:
                found.append(f"{la}/{lb} {v:.0f} mm3")
    return found


def stock(cuts, lengths):
    """Buying lengths for a list of cut lengths in mm, as {stock length: qty}.
    Longest cut first, each into the first length with room or else a new
    length of the longest stock; then each length shrinks to the shortest
    stock length that holds it."""
    def need(cs):
        return 2 * END_TRIM + sum(cs) + KERF * (len(cs) - 1)

    longest = lengths[-1]
    bought = []
    for c in sorted(cuts, reverse=True):
        if need([c]) > longest:
            raise ValueError(f"a {c:.0f} mm cut is longer than any stock length")
        for cs in bought:
            if need(cs + [c]) <= longest:
                cs.append(c)
                break
        else:
            bought.append([c])
    buy = {}
    for cs in bought:
        s = next(s for s in lengths if need(cs) <= s)
        buy[s] = buy.get(s, 0) + 1
    return buy


def money(x):
    return "" if x is None else f"${x:,.2f}"


def option(p):
    """A price entry as a markdown link with its retailer."""
    return f"[{p['product']}]({p['url']}), {p['retailer']}"


def materials(bal_rows, deck_rows, n_bolts, trim_pieces):
    """Write MATERIALS.md: the new timber in buying lengths, the fixings, where
    to buy them and what they cost, from the two cut lists and prices.py.
    Returns the timber rows and the total, for printing."""
    wait = not deck.STRENGTHENING_CONFIRMED
    filler = f"{deck.DECKING_W:.0f}x{deck.DECKING_T:.0f} decking, cut down its length"
    groups = {}  # what to buy -> [(use, length, qty)]
    waits = set()  # what to buy that waits on the engineer
    spared = set()
    for m, s, l, q, _ in bal_rows:
        groups.setdefault(s, []).append((NAMES[m], l, q))
        if m in SPARES and m not in spared:
            groups[s].append((f"spare {NAMES[m]}", l, SPARES[m]))
            spared.add(m)
        if m == "Post":
            waits.add(s)
    for m, s, l, q in deck_rows:
        if m.startswith("New ") and m != "New screw":
            key = filler if m == "New filler" else s
            groups.setdefault(key, []).append((NAMES[m], l, q))
            waits.add(key)

    timber = []
    for key, uses in groups.items():
        p = prices.TIMBER.get(key)
        sold = (p or {}).get("lengths")
        buy = stock([l for _, l, q in uses for _ in range(q)], sorted(sold) if sold else STOCK_LENGTHS)
        metres = sum(s * q for s, q in buy.items()) / 1000
        cost = (sum(q * sold[s] for s, q in buy.items()) if sold
                else p["per_m"] * metres if p and p.get("per_m") else None)
        cost = None if cost is None else round(cost, 2)  # to the cent, so the totals add up
        timber.append({"key": key, "cuts": ", ".join(f"{q} x {l} mm {u}" for u, l, q in uses),
                       "buy": ", ".join(f"{q} x {s / 1000:.1f} m" for s, q in sorted(buy.items(), reverse=True)),
                       "metres": metres, "waits": key in waits, "price": p, "cost": cost})

    def qty(*members):
        return sum(r[3] for r in list(bal_rows) + list(deck_rows) if r[0] in members)

    rails, posts, palings = qty("TopRail", "BottomRail"), qty("Post"), qty("Paling")
    fixings = []
    for fid, item, n, use, waits_on in [
        ("bolt", f"M12 x {BOLT_LEN} bolt", n_bolts, "posts to the double joist, 2 each (MBIE Figure 4.8)", True),
        ("nut", "M12 nut", n_bolts, "one per bolt", True),
        ("washer", f"{WASHER:.0f}x{WASHER:.0f}x{WASHER_T:.0f} square washer", 2 * n_bolts,
         "under each bolt head and nut", True),
        ("spax", "SPAX 10x200 screw", qty("New screw"), "new joists and nogs (SPAX sheet No. 4)", True),
        ("nail100", "100x3.75 nail", rails * 2 * RAIL_NAILS + posts * CAP_NAILS,
         f"rails to posts, {RAIL_NAILS} skewed at each end; cap to posts, {CAP_NAILS} into each (MBIE 4.2.7)", False),
        ("nail60", "60x3.15 nail", palings * 2 * PALING_NAILS,
         f"palings, {PALING_NAILS} into each rail (MBIE 4.2.7). For 75 mm palings, pre-drill or use screws", False),
        ("block", "Screws for the corner block", None, "block to both corner posts and up into both caps", False),
        ("trim", "Fixings for the edge trim", None, f"the {trim_pieces} pieces of trim left between the post cuts", True),
        ("filler", "Fixings for the filler strip", None, "filler strip to the new long-edge joist", True),
    ]:
        p = prices.FIXINGS.get(fid)
        packs = cost = None
        if p and "price" in p:
            packs = -(-n // p["pack"]) if n else 1
            cost = packs * p["price"]
        fixings.append({"id": fid, "item": item, "qty": "not decided" if n is None else n, "use": use,
                        "waits": waits_on, "price": p, "packs": packs, "cost": cost})

    extras = [dict(e, cost=e["price"]) for e in prices.EXTRAS]
    priced = [r for r in timber + fixings + extras if r["cost"] is not None]
    total = sum(r["cost"] for r in priced)
    total_wait = sum(r["cost"] for r in timber + fixings if r["cost"] is not None and r["waits"])
    unpriced = ([r["key"] for r in timber if r["cost"] is None]
                + [r["item"].lower() for r in fixings if r["cost"] is None and not (r["price"] or {}).get("included")])
    guessed = [r["key"] for r in timber if r["price"] and r["price"].get("estimate")]

    def yes(w):
        return "Yes" if w and wait else ""

    lines = [
        "# Materials",
        "",
        "Generated by [build.py](build.py) from the models and [prices.py](prices.py), so don't edit",
        "it by hand: change the design or the prices and rerun the build. It lists only new parts,",
        "not the existing deck.",
        "",
    ]
    if wait:
        lines += [
            "**Don't buy anything yet.** SPAX or an engineer hasn't agreed the second",
            "joists (`STRENGTHENING_CONFIRMED` in [deck/build.py](../deck/build.py)).",
            "The parts marked \"waits on the engineer\" change if they don't.",
            "",
        ]
    lines += [
        "## Budget",
        "",
        f"About **{money(total)}** for the materials, at the prices below"
        + (f", {money(total_wait)} of it for parts that wait on the engineer." if wait else "."),
        f"Prices checked on the retailers' websites on {prices.CHECKED}, with no store chosen.",
    ]
    if guessed:
        lines.append(f"Guessed, not found online: {', '.join(guessed)}.")
    if unpriced:
        lines.append(f"Not in the total: {', '.join(unpriced)}.")
    lines += [
        "Tools are budgeted separately in the [README](README.md#tools).",
        "",
        "## Timber",
        "",
        "SG8, radiata pine treated H3.2; the palings may be SG6. See the",
        "[balustrade README](../balustrade/README.md).",
        "",
        "| Buy | Cuts | Lengths to buy | Metres | Cost | Waits on the engineer |",
        "|---|---|---|---|---|---|",
    ]
    lines += [f"| {r['key']} | {r['cuts']} | {r['buy']} | {r['metres']:.1f} | {money(r['cost'])} | {yes(r['waits'])} |"
              for r in timber]
    lines += [
        "",
        f"Buying lengths assume stock from {STOCK_LENGTHS[0] / 1000:.1f} to {STOCK_LENGTHS[-1] / 1000:.1f} m "
        f"in 0.6 m steps, unless the option below",
        f"is sold only in some lengths, a {KERF:.0f} mm saw cut, and {END_TRIM:.0f} mm off each end "
        "of each length.",
        "The cap lengths are to the long point of the mitre. Spares: "
        + ", ".join(f"{q} {NAMES[m]}{'s' if q > 1 else ''}" for m, q in SPARES.items()) + ".",
        "",
        "## Fixings",
        "",
        "Type 304 stainless throughout, as MBIE 4.2.7 says for treated timber.",
        "",
        "| Item | Quantity | For | Buy | Cost | Waits on the engineer |",
        "|---|---|---|---|---|---|",
    ]
    for r in fixings:
        p = r["price"] or {}
        buy = p.get("included", f"{r['packs']} x {p['pack']}" if r["packs"] and p["pack"] > 1
                    else f"{r['packs']}" if r["packs"] else "")
        lines.append(f"| {r['item']} | {r['qty']} | {r['use']} | {buy} | {money(r['cost'])} | {yes(r['waits'])} |")
    lines += [
        "",
        "## Where to buy",
        "",
        "One option for each, and other prices seen. Most timber is from Bunnings, the only one of",
        "the four that shows timber prices without a store chosen. PlaceMakers shows timber as",
        "\"POA\" until you choose a store, Mitre 10 hides some prices until you do, and Carters",
        "shows its catalogue only to trade account holders: ask a branch for an estimate.",
        "",
        "| Item | Option | Price | Other prices seen | Notes |",
        "|---|---|---|---|---|",
    ]
    for r in timber:
        p = r["price"]
        if not p:
            lines.append(f"| {r['key']} | not found | | | |")
            continue
        price = (", ".join(f"{money(v)} for {k / 1000:.1f} m" for k, v in sorted(p["lengths"].items()))
                 if p.get("lengths") else f"{money(p['per_m'])}/m" + (" (guess)" if p.get("estimate") else ""))
        lines.append(f"| {r['key']} | {option(p)} | {price} | {p.get('others', '')} | {p.get('note', '')} |")
    for r in fixings:
        p = r["price"]
        if not p or p.get("included"):
            continue
        pack = f"pack of {p['pack']}" if p["pack"] > 1 else "each"
        if r["id"].startswith("nail"):
            pack = f"box of about {p['pack']}"
        lines.append(f"| {r['item']} | {option(p)} | {money(p['price'])} {pack} | {p.get('others', '')} "
                     f"| {p.get('note', '')} |")
    for e in extras:
        lines.append(f"| {e['item']} | {option(e)} | {money(e['price'])} | {e.get('others', '')} | {e.get('note', '')} |")
    lines += [
        "",
        "## Also",
        "",
        "- Stain or paint, if you want a finish. Not priced.",
        "- A length of the edge trim's material, 90x30 in the model. Moving the long",
        "  edge's trim out 45 mm leaves the short edge's trim 45 mm short at the",
        "  corner, and old trim can break coming off. Not priced: what it's made of",
        "  isn't recorded.",
        "",
        "Tools are listed in the [README](README.md#tools).",
    ]
    with open(MATERIALS, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return timber, total


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    joint, block = bal.VARIANTS[VARIANT]
    bal_parts, _ = bal.design_parts(joint, block)
    deck_parts = deck.deck_parts()
    deck_bbs = [(l, s.BoundBox) for l, s in deck_parts]
    measured = deck.JOIST_CENTRES is not None

    # Bolt the posts: the long run first, then the short run, so each bolt
    # pair clears the ones already placed (they meet at the corner).
    shapes = dict(bal_parts + deck_parts)
    fixings, bolts, holes, placed, allowed = [], [], {}, [], []
    for run in (Run(True), Run(False)):
        posts = sorted((l for l, _ in bal_parts if l.startswith(f"{run.tag}_Post")), key=lambda l: int(l[len(run.tag) + 5:]))
        for label in posts:
            post = shapes[label]
            a, blocked = place_bolts(run, post, deck_bbs, placed)
            bb = post.BoundBox
            centre = (bb.XMin if run.along_x else bb.YMin) + bal.POST / 2
            fixings.append({"post": label, "a": a, "offset": None if a is None else a - centre, "blocked": blocked})
            if a is None:
                continue
            for name, z in zip(("Upper", "Lower"), BOLT_Z):
                bl = f"{label}_Bolt{name}"
                bolts.append((bl, bolt(run, a, z)))
                placed += [(bl, e) for e in inside_envelopes(run, a, z)]
                allowed += [{bl, j} for j in blocked]
                hole = run.cyl(BOLT_D / 2, a, -bal.POST, JOINT_T, z)
                for target in [label] + [l for l, _ in deck_parts if l.startswith(run.plies)]:
                    holes.setdefault(target, []).append(hole)

    # Cut the edge trim away at each post, back to the joist face
    for run in (Run(True), Run(False)):
        cuts = []
        for fx in fixings:
            if fx["post"].startswith(run.tag):
                bb = shapes[fx["post"]].BoundBox
                p0 = bb.XMin if run.along_x else bb.YMin
                fx["trim_cut"] = (p0 - TRIM_CLEARANCE, p0 + bal.POST + TRIM_CLEARANCE)
                cuts.append(run.box(*fx["trim_cut"], -deck.TRIM_T, 0, -deck.TRIM_H, 0))
        shapes[f"Trim_{run.tag}"] = shapes[f"Trim_{run.tag}"].cut(cuts)

    # Drill the posts and plies for the bolts
    for target, hs in holes.items():
        shapes[target] = shapes[target].cut(hs)
    parts = deck.drill([(l, shapes[l]) for l, _ in deck_parts]) + [(l, shapes[l]) for l, _ in bal_parts] + bolts

    save(OUT_DIR, "deck_with_balustrade", parts)

    with open(os.path.join(OUT_DIR, "deck_with_balustrade_fixings.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["post", "bolt_centre_along_run_mm", "off_post_centre_mm", "bolt_heights_mm", "blocked_by",
                    "trim_cut_from_mm", "trim_cut_to_mm"])
        for fx in fixings:
            w.writerow([fx["post"], "" if fx["a"] is None else f"{fx['a']:.0f}",
                        "" if fx["offset"] is None else f"{fx['offset']:+.0f}",
                        " / ".join(f"{z:.0f}" for z in BOLT_Z), " ".join(fx["blocked"]),
                        *(f"{t:.0f}" for t in fx["trim_cut"])])

    n_bolts = 2 * len([f for f in fixings if f["a"] is not None])
    trim_pieces = len(shapes["Trim_Long"].Solids) + len(shapes["Trim_Short"].Solids)
    timber, total = materials(bal.cut_list(bal_parts, joint), deck.cut_list(deck_parts), n_bolts, trim_pieces)

    print(f"Joist centres: {'measured' if measured else 'PLACEHOLDER, not measured'}")
    print(f"Bolts: {n_bolts} x M12 x {BOLT_LEN} "
          f"(grip {GRIP:.0f} mm: {bal.POST:.0f} post + {JOINT_T:.0f} framing + 2 washers), "
          f"at {BOLT_Z[0]:.0f} and {BOLT_Z[1]:.0f} mm below the deck surface")
    print("Post fixings (bolt centre along the run, and off the post's centre):")
    for fx in fixings:
        if fx["a"] is None:
            print(f"  {fx['post']:12} no position clears the framing")
            continue
        note = f"  blocked by {', '.join(fx['blocked'])}" if fx["blocked"] else ""
        print(f"  {fx['post']:12} {fx['a']:7.0f} mm  ({fx['offset']:+.0f}){note}")

    print("Edge trim cuts (along the run, from the outside corner of the framing, not of the trim):")
    for fx in fixings:
        print(f"  {fx['post']:12} {fx['trim_cut'][0]:7.0f} to {fx['trim_cut'][1]:.0f} mm")
    print(f"Timber to buy (all of {os.path.relpath(MATERIALS, ROOT)}):")
    for r in timber:
        print(f"  {r['key']:12} {r['buy']}")
    print(f"Materials budget: ${total:,.2f}")

    posts = [shapes[f["post"]] for f in fixings]
    trims = [shapes["Trim_Long"], shapes["Trim_Short"]]
    trim_gap = min(p.distToShape(t)[0] for p in posts for t in trims)
    blocked = [f["post"] for f in fixings if f["blocked"]]
    unplaced = [f["post"] for f in fixings if f["a"] is None]
    clashes = overlaps(parts, allowed)
    results = [
        ("Runs fit the deck", bal.LONG_RUN <= deck.LENGTH and bal.SHORT_RUN <= deck.WIDTH,
         f"long {bal.LONG_RUN:.0f} of {deck.LENGTH:.0f} mm, short {bal.SHORT_RUN:.0f} of {deck.WIDTH:.0f} mm"),
        ("Posts flush with the new joist's bottom", all(abs(p.BoundBox.ZMin - deck.NEW_BOTTOM) < 0.01 for p in posts),
         f"post bottoms at {deck.NEW_BOTTOM:.0f} mm (MBIE Figure 4.8)"),
        ("Posts bear on the outer joist",
         all(shapes[f["post"]].distToShape(shapes[("Boundary" if f["post"].startswith("Long") else "Edge") + "_Ply0"])[0] < 0.01
             for f in fixings), f"{len(posts)} posts flat against it"),
        ("Posts bolt to a double joist", deck.EDGE_PLIES >= 2, f"{deck.EDGE_PLIES} behind each post, MBIE 4.2.7.2 wants 2"),
        ("Edge trim clears the posts", trim_gap >= TRIM_CLEARANCE - 0.01, f"nearest {trim_gap:.1f} mm, want {TRIM_CLEARANCE:.0f}"),
        ("Strengthening agreed by SPAX or an engineer", True if deck.STRENGTHENING_CONFIRMED else "TODO",
         "confirmed" if deck.STRENGTHENING_CONFIRMED else "proposed only, don't build yet"),
        ("Every post has a bolt position", not unplaced, ", ".join(unplaced) or f"{len(fixings)} posts"),
        ("Bolts clear the joists", "TODO" if blocked and not measured else not blocked,
         (f"{len(blocked)} posts have a joist end behind every bolt position: {', '.join(blocked)}" if blocked
          else "every nut and washer clears the joists by at least "
          f"{CLEARANCE:.0f} mm") + ("" if measured else " (joist positions are placeholders)")),
        ("Nothing else clashes", not clashes, "; ".join(clashes[:5]) or f"{len(parts)} parts, no overlaps"),
    ]
    print("Checks:")
    failed = False
    for check, ok, detail in results:
        status = ok if ok == "TODO" else ("PASS" if ok else "FAIL")
        print(f"  {status:4}  {check}: {detail}")
        failed = failed or status == "FAIL"
    if failed:
        sys.stdout.flush()  # FreeCADCmd drops unflushed output on sys.exit
        sys.exit(1)


# FreeCADCmd runs a script under its file name ("build"), not "__main__".
if __name__ in ("__main__", "build"):
    main()
