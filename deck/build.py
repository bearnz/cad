"""Deck: the existing deck and the end of the fence bolted to it, plus the
proposed joists that double its balustraded edges, for the balustrade to bolt onto.

Run with FreeCAD's own Python (from the repo root):
    "C:\\Program Files\\FreeCAD 1.1\\bin\\FreeCADCmd.exe" deck/build.py

Writes out/deck.FCStd, out/deck.step and out/deck_cut_list.csv, and the deck as
it is now, without the proposed joists, as out/deck_existing.FCStd and .step.
Prints the joist layout, cut list and checks, and exits 1 if any check fails. A
check that waits on a measurement prints TODO, not FAIL.

Coordinates match balustrade/build.py, in mm: the origin is the outside corner
where the two balustraded edges meet, the long edge runs along +X, the short
edge along +Y, and z = 0 is the deck surface. The outside faces of the edge
framing, once strengthened, are at x = 0 and y = 0. The new long-edge joist goes
outside the existing one, so the existing deck starts at y = JOIST_T.

Proposed, not confirmed: the strengthening adapts SPAX's Timber Construction
Application Sheet No. 4 (July 2020). See README.md.

Joist names follow MBIE's Guidance on Barrier Design (1.2): a boundary joist
runs across the outer ends of the joists; an edge joist is the outermost joist,
parallel to the others.
"""

import csv
import math
import os
import sys

import FreeCAD as App
import Part

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from save_model import save

# --- Deck (measured or reported by Josh) -----------------------------------
LENGTH = 6000.0  # long edge, along X (about 6 m)
OLD_WIDTH = 3000.0  # short edge of the existing deck, along Y (about 3 m)
DECK_HEIGHT = 960.0  # deck surface above the ground at the highest point
# The joists run along the short edge (Y). Each balustraded edge has a single
# existing outer joist: a boundary joist along the long edge and an edge joist
# along the short edge. The only doubled timber is the bearer.
JOIST_D, JOIST_T = 195.0, 45.0  # existing joists' depth and thickness, as measured (about 15 years old)
EDGE_PLIES = 2  # joists side by side on the balustraded edges: one existing, one new
DECKING_W, DECKING_T = 90.0, 30.0  # hardwood boards along X; thickness measured, width a placeholder
# Doubled bearer under the joists, running the deck's length: thickness, how
# far its near side is in from the existing long edge, and depth.
BEARER_T, BEARER_IN, BEARER_D = 95.0, 400.0, 190.0
# Piles under the bearer, square: the first PILE_FIRST from the outside of the
# short edge, then PILE_GAP clear between each, the last near the far end.
# Drawn centred under the bearer and down to DECK_HEIGHT, though the ground
# isn't level.
PILE, PILE_FIRST, PILE_GAP, PILES = 130.0, 560.0, 1190.0, 5
# Blocking: a row along the deck's length, one piece of joist-sized timber in
# each bay between the joists, staggered. Its near side is 1450 mm in from the
# existing long edge in the bay at the short edge, 1495 mm in the next, and so
# on alternately.
BLOCKING_IN = (1450.0, 1495.0)
# Centre of each joist between the edge joists, as x from the corner. The side
# nearest the corner is every 400 mm, give or take 10 mm.
JOIST_CENTRES = [400.0 * i + JOIST_T / 2 for i in range(1, 15)]
# Edge trim on the two balustraded edges: it stands 30 mm out from the outside
# face of the outer joist and runs 90 mm down from the deck surface, in front
# of the joist, with no packing behind it. Nailed on, and it looks like the
# decking timber. Modelled as one solid piece per edge. On the long edge it stops
# at the fence; how far along the short edge it goes isn't recorded (here, all of it).
TRIM_T, TRIM_H = 30.0, 90.0

# --- Existing fence at the long edge's far end -----------------------------
# Bolted to the deck, by its end post, against the outside of the existing
# boundary joist (Josh). The post stops just below the framing, so it isn't in
# the ground there. Everything here is a placeholder, estimated from photos,
# until FENCE_MEASURED. Its bolts aren't modelled.
FENCE_MEASURED = False
# Outside corner to the cover board on the post's near face. Assumes the
# balustrade's 5204 mm run was measured to the board, not to the post behind it.
FENCE_COVER_X = 5204.0
FENCE_COVER_T = 25.0
FENCE_POST, FENCE_POST_BOTTOM = 95.0, 210.0  # square post, and how far below the deck surface it ends
FENCE_TOP = 1200.0  # top of the cover board above the deck surface; a guess
FENCE_LIFT = 30.0  # deck surface to the bottom of the cover board and palings
FENCE_IN = 15.0  # how far the cover board runs in over the deck, past the joist's outside face
FENCE_PALING_T = 25.0
FENCE_GATE_OUT = 150.0  # fence post's outside face to the gate's edge, where the latch is
FENCE_POST_X = FENCE_COVER_X + FENCE_COVER_T  # the post's near face

# --- Proposed strengthening (new timber and screws) ------------------------
# SPAX sheet No. 4: a double boundary joist, with 2 x SPAX 10x200 A4 through both
# plies into each joist end and nog, 20 mm from the joist's top and bottom, at
# 15 degrees towards its middle. Nogs also get 2 from the next joist's far side.
SCREW_D, SCREW_LEN, SCREW_EDGE, SCREW_ANGLE = 10.0, 200.0, 20.0, 15.0
# The new timber is the standard 190x45 rather than the old joists' aged size,
# with its top level with theirs. Screws and bolts are set from its depth.
NEW_D = 190.0
# Placeholders: the long edge's new joist stops FENCE_GAP short of the fence
# post, which is in its way; nog spacing, which SPAX doesn't label. The new
# short-edge joist goes where the blocking meets the edge joist, so the blocking
# comes out, is cut 45 mm shorter and goes back as one of the nogs, in place of
# the new nog that would be at 1600.
FENCE_GAP = 5.0
NEW_LONG_END = FENCE_POST_X - FENCE_GAP
# Least distance from a tie's screws to the end of the new long-edge joist. Not
# from SPAX: a placeholder, 5 screw diameters.
TIE_END = 5 * SCREW_D
# Stopping there leaves the joist's last tie about 340 mm short of the last
# balustrade post, so an end block goes behind that post for it to screw into: a
# short joist from the boundary joist back over the bearer. Its x centre is just
# clear of that post's nuts. Position, length and fixing are for the engineer.
END_BLOCK = 5110.0
NOG_CENTRES = [400.0, 800.0, 1200.0, 2000.0]  # new nogs, as y from the corner
STRENGTHENING_CONFIRMED = False  # True once SPAX or an engineer has agreed it

# --- Not measured yet: placeholders ----------------------------------------
MAX_JOIST_SPACING = 450.0
DECKING_GAP = 4.0  # between boards

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out")

JOIST_TOP = -DECKING_T
JOIST_BOTTOM = JOIST_TOP - JOIST_D
NEW_BOTTOM = JOIST_TOP - NEW_D
WIDTH = OLD_WIDTH + JOIST_T  # with the new long-edge joist outside the old one
EDGE_T = EDGE_PLIES * JOIST_T  # thickness of the outer framing on the balustraded edges


def box(x0, x1, y0, y1, z0, z1):
    """Axis-aligned box from two corners, any order."""
    x0, x1 = sorted((x0, x1))
    y0, y1 = sorted((y0, y1))
    z0, z1 = sorted((z0, z1))
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, App.Vector(x0, y0, z0))


def joist_centres():
    """x of each joist between the two edge joists."""
    if JOIST_CENTRES is not None:
        return list(JOIST_CENTRES)
    first = EDGE_T - JOIST_T / 2  # inner ply of the edge joist
    last = LENGTH - JOIST_T / 2  # far edge joist
    bays = math.ceil((last - first) / MAX_JOIST_SPACING)
    return [first + (last - first) * i / bays for i in range(1, bays)]


NEW = ("Boundary_Ply0", "Edge_Ply1")  # the added joists


def is_new(label):
    """Whether a part is proposed rather than on the deck now."""
    return label in NEW or label.startswith(("Nog", "Filler", "Screw", "EndBlock"))


def ties():
    """(name, x centre) of what the new long-edge joist is screwed into: the new
    short-edge joist, each joist end far enough from its own end, and the end
    block."""
    joists = [(f"Joist{i}", c) for i, c in enumerate(joist_centres()) if c + TIE_END <= NEW_LONG_END]
    return [("Edge", EDGE_T - JOIST_T / 2)] + joists + [("EndBlock", END_BLOCK)]


def nogs():
    """(label, y centre) of each nog: the new ones and the refitted blocking."""
    return [(f"Nog{i}", y) for i, y in enumerate(NOG_CENTRES)] + [("Blocking0", JOIST_T + BLOCKING_IN[0] + JOIST_T / 2)]


def blocking(x0):
    """The row of blocking as (label, shape), one piece per bay between the
    joists, from the short edge to the far edge joist. The first piece starts
    at x0: EDGE_T once it's refitted inside the new joist, JOIST_T as it is now."""
    faces = [x0] + [f for c in joist_centres() for f in (c - JOIST_T / 2, c + JOIST_T / 2)] + [LENGTH - JOIST_T]
    parts = []
    for i, (a, b) in enumerate(zip(faces[::2], faces[1::2])):
        y = JOIST_T + BLOCKING_IN[i % 2]  # the existing long edge is at y = JOIST_T
        parts.append((f"Blocking{i}", box(a, b, y, y + JOIST_T, JOIST_BOTTOM, JOIST_TOP)))
    return parts


def framing():
    """Joists as a list of (label, shape). The boundary joists run the full
    length; the edge joists and joists fit between them."""
    parts = []
    y_in, y_out = EDGE_T, WIDTH - JOIST_T  # between the boundary joists
    # Ply 0 is the outside one. New: the long edge's outside ply and the short
    # edge's inside ply (see NEW).
    for p, (end, bottom) in enumerate(((NEW_LONG_END, NEW_BOTTOM), (LENGTH, JOIST_BOTTOM))):
        parts.append((f"Boundary_Ply{p}", box(0, end, p * JOIST_T, (p + 1) * JOIST_T, bottom, JOIST_TOP)))
    for p, bottom in enumerate((JOIST_BOTTOM, NEW_BOTTOM)):
        parts.append((f"Edge_Ply{p}", box(p * JOIST_T, (p + 1) * JOIST_T, y_in, y_out, bottom, JOIST_TOP)))
    for i, y in enumerate(NOG_CENTRES):
        parts.append((f"Nog{i}", box(EDGE_T, joist_centres()[0] - JOIST_T / 2, y - JOIST_T / 2, y + JOIST_T / 2,
                                     NEW_BOTTOM, JOIST_TOP)))
    parts.append(("EndBlock", box(END_BLOCK - JOIST_T / 2, END_BLOCK + JOIST_T / 2, EDGE_T,
                                  JOIST_T + BEARER_IN + BEARER_T, NEW_BOTTOM, JOIST_TOP)))
    # The far long side is fixed to the house; how isn't recorded.
    parts.append(("FarBoundary_Joist", box(0, LENGTH, y_out, WIDTH, JOIST_BOTTOM, JOIST_TOP)))
    parts.append(("FarEdge_Joist", box(LENGTH - JOIST_T, LENGTH, y_in, y_out, JOIST_BOTTOM, JOIST_TOP)))
    bearer = JOIST_T + BEARER_IN  # the existing long edge is at y = JOIST_T
    parts.append(("Bearer", box(0, LENGTH, bearer, bearer + BEARER_T, JOIST_BOTTOM - BEARER_D, JOIST_BOTTOM)))
    mid = bearer + BEARER_T / 2
    for i in range(PILES):
        x = PILE_FIRST + i * (PILE + PILE_GAP)
        parts.append((f"Pile{i}", box(x, x + PILE, mid - PILE / 2, mid + PILE / 2, -DECK_HEIGHT, JOIST_BOTTOM - BEARER_D)))
    parts += blocking(EDGE_T)
    for i, c in enumerate(joist_centres()):
        parts.append((f"Joist{i}", box(c - JOIST_T / 2, c + JOIST_T / 2, y_in, y_out, JOIST_BOTTOM, JOIST_TOP)))
    return parts


def screw(x, y, z, dx, dy, up):
    """One 10x200 screw as a cylinder, head at (x, y, z), heading along (dx, dy)
    and up or down at SCREW_ANGLE. The head is sunk just enough that its tilted
    end doesn't stand proud of the joist."""
    t = math.radians(SCREW_ANGLE)
    axis = App.Vector(dx * math.cos(t), dy * math.cos(t), up * math.sin(t))
    return Part.makeCylinder(SCREW_D / 2, SCREW_LEN, App.Vector(x, y, z) + axis * (SCREW_D / 2 * math.tan(t)), axis)


def screws():
    """The screws that tie the doubled edges to the joist ends and the nogs."""
    heights = (("Top", JOIST_TOP - SCREW_EDGE, -1), ("Bottom", NEW_BOTTOM + SCREW_EDGE, 1))
    parts = []
    for name, c in ties():
        parts += [(f"Screw_{name}_{h}", screw(c, 0, z, 0, 1, up)) for h, z, up in heights]
    back = joist_centres()[0] + JOIST_T / 2
    for name, y in nogs():
        parts += [(f"Screw_{name}_Front{h}", screw(0, y, z, 1, 0, up)) for h, z, up in heights]
        parts += [(f"Screw_{name}_Back{h}", screw(back, y, z, -1, 0, up)) for h, z, up in heights]
    return parts


def decking():
    """Boards along X from the old outer joist's face across to the far side.
    The last board is ripped to fit. A filler strip covers the new joist."""
    parts, y, i = [("Filler", box(0, NEW_LONG_END, 0, JOIST_T, JOIST_TOP, 0))], JOIST_T, 0
    while y < WIDTH - 0.01:
        w = min(DECKING_W, WIDTH - y)
        parts.append((f"Decking{i}", box(0, LENGTH, y, y + w, JOIST_TOP, 0)))
        y += w + DECKING_GAP
        i += 1
    return parts


def trim():
    """Edge trim outside the framing on the two balustraded edges, refitted over
    the new joist on the long edge. The long edge's piece runs through the
    corner and stops at the fence, as it does now."""
    return [("Trim_Long", box(-TRIM_T, NEW_LONG_END, -TRIM_T, 0, -TRIM_H, 0)),
            ("Trim_Short", box(-TRIM_T, 0, 0, WIDTH, -TRIM_H, 0))]


def fence():
    """The end of the existing fence that meets the long edge: the post bolted to
    the boundary joist, the cover board on its near face, the palings along the
    deck side, and the fixed panel out to the gate. The rest isn't modelled."""
    x, y_in, y_out = FENCE_POST_X, JOIST_T, JOIST_T - FENCE_POST  # the post's near, deck-side and outside faces
    panel = x + FENCE_POST / 2
    return [
        ("Fence_Post", box(x, x + FENCE_POST, y_out, y_in, -FENCE_POST_BOTTOM, FENCE_TOP)),
        ("Fence_Cover", box(FENCE_COVER_X, x, y_out, y_in + FENCE_IN, FENCE_LIFT, FENCE_TOP)),
        ("Fence_Palings", box(FENCE_COVER_X, LENGTH, y_in + FENCE_IN, y_in + FENCE_IN + FENCE_PALING_T, FENCE_LIFT, FENCE_TOP)),
        ("Fence_GatePanel", box(panel, panel + FENCE_PALING_T, y_out - FENCE_GATE_OUT, y_out, -DECK_HEIGHT, FENCE_TOP)),
    ]


def existing_parts():
    """The deck as it is now, with the fence: nothing proposed, no screw holes, the
    blocking at its full length, and the trim still against the old long-edge
    joist, stopping at the fence post."""
    names = {"Boundary_Ply1": "Boundary_Joist", "Edge_Ply0": "Edge_Joist"}
    parts = [(names.get(label, label), blocking(JOIST_T)[0][1] if label == "Blocking0" else shape)
             for label, shape in framing() + decking() if not is_new(label)]
    return parts + fence() + [("Trim_Long", box(-TRIM_T, FENCE_POST_X, JOIST_T - TRIM_T, JOIST_T, -TRIM_H, 0)),
                              ("Trim_Short", box(-TRIM_T, 0, JOIST_T, WIDTH, -TRIM_H, 0))]


def deck_parts():
    """All parts of the deck and the fence, as a list of (label, shape). The
    framing isn't drilled for the screws yet: see drill()."""
    return framing() + decking() + trim() + fence() + screws()


def drill(parts):
    """The same parts with the framing drilled for the screws. Measure parts
    before this: the holes loosen their bounding boxes by a few millimetres."""
    screwed = [s for label, s in parts if label.startswith("Screw")]
    drilled = []
    for label, shape in parts:
        if label.startswith(("Boundary", "Edge", "Joist", "Nog", "Blocking", "EndBlock")):
            hits = [s for s in screwed if s.BoundBox.intersect(shape.BoundBox)]
            shape = shape.cut(hits) if hits else shape
        drilled.append((label, shape))
    return drilled


def existing_check(parts):
    """(name, ok, detail): the existing deck's size without the fence, and no two
    parts overlapping."""
    boxes = [s.BoundBox for label, s in parts if not label.startswith("Fence")]
    size = [max(b.XMax for b in boxes) - min(b.XMin for b in boxes), max(b.YMax for b in boxes) - min(b.YMin for b in boxes)]
    want = [LENGTH + TRIM_T, OLD_WIDTH + TRIM_T]
    clashes = [f"{a}/{b}" for i, (a, s) in enumerate(parts) for b, t in parts[i + 1:]
               if s.BoundBox.intersect(t.BoundBox) and s.common(t).Volume > 1]
    ok = not clashes and all(abs(a - b) < 0.01 for a, b in zip(size, want))
    return ("Existing deck", ok, f"{len(parts)} parts, {size[0]:.0f} x {size[1]:.0f} mm with the trim "
            f"(want {want[0]:.0f} x {want[1]:.0f}), " + (", ".join(clashes) or "no overlaps"))


def checks(parts):
    """Return a list of (name, ok, detail)."""
    centres = [EDGE_T - JOIST_T / 2] + joist_centres() + [LENGTH - JOIST_T / 2]
    widest = max(b - a for a, b in zip(centres, centres[1:]))
    boards = [s for label, s in parts if label.startswith("Decking")]
    last = min(s.BoundBox.YLength for s in boards)
    shapes = dict(parts)
    tied = [n for n, _ in ties()]
    loose = [n for n in tied if f"Screw_{n}_Top" not in shapes or f"Screw_{n}_Bottom" not in shapes]
    end = NEW_LONG_END - max(c for _, c in ties())
    fence_gap = shapes["Boundary_Ply0"].distToShape(shapes["Fence_Post"])[0]
    reach = SCREW_LEN * math.cos(math.radians(SCREW_ANGLE)) - EDGE_T
    return [
        ("Doubled long edge tied", not loose and reach > 0 and end >= TIE_END,
         f"{len(tied)} ties, the last {end:.0f} mm from the new joist's end (want {TIE_END:.0f}), screws {reach:.0f} mm into each"
         if not loose else ", ".join(loose)),
        ("New joist clears the fence post", fence_gap >= FENCE_GAP - 0.01, f"{fence_gap:.0f} mm, want {FENCE_GAP:.0f}"),
        ("Fence measured", True if FENCE_MEASURED else "TODO",
         "measured" if FENCE_MEASURED else "estimated from photos, so its position and the new joist's length may change"),
        ("Joist spacing", widest <= MAX_JOIST_SPACING + 0.01, f"widest {widest:.0f} mm centres, max {MAX_JOIST_SPACING:.0f}"),
        ("Decking covers the deck", abs(max(s.BoundBox.YMax for s in boards) - WIDTH) < 0.01,
         f"{len(boards)} boards, the last ripped to {last:.0f} mm"),
        ("Doubled balustrade edges", EDGE_PLIES >= 2, f"{EDGE_PLIES} x {JOIST_T:.0f} mm = {EDGE_T:.0f} mm behind the posts, MBIE 4.2.7 wants 2"),
    ]


def cut_list(parts):
    """Rows of (member, section, length, qty), grouped by member and length,
    without the fence."""
    old, new = f"{JOIST_D:.0f}x{JOIST_T:.0f}", f"{NEW_D:.0f}x{JOIST_T:.0f}"
    sections = {"Decking": f"{DECKING_W:.0f}x{DECKING_T:.0f}", "Trim": f"{TRIM_H:.0f}x{TRIM_T:.0f}",
                "Filler": f"{JOIST_T:.0f}x{DECKING_T:.0f}", "Screw": f"10x{SCREW_LEN:.0f}", "Nog": new, "EndBlock": new,
                "Bearer": f"{BEARER_D:.0f}x{BEARER_T:.0f}", "Blocking": old, "Pile": f"{PILE:.0f}x{PILE:.0f}"}
    counts = {}
    for label, shape in parts:
        if label.startswith("Fence"):
            continue
        member = next((m for m in sections if label.startswith(m)), "Joist")
        section = sections.get(member, new if label in NEW else old)
        if is_new(label):
            member = "New " + member.lower()
        bb = shape.BoundBox
        length = SCREW_LEN if "screw" in member else bb.ZLength if member == "Pile" else max(bb.XLength, bb.YLength)
        key = (member, section, round(length))
        counts[key] = counts.get(key, 0) + 1
    return sorted((m, s, l, q) for (m, s, l), q in counts.items())


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    parts, existing = deck_parts(), existing_parts()
    save(OUT_DIR, "deck", drill(parts))
    save(OUT_DIR, "deck_existing", existing)

    rows = cut_list(parts)
    with open(os.path.join(OUT_DIR, "deck_cut_list.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["member", "section_mm", "length_mm", "qty"])
        w.writerows(rows)

    source = "measured" if JOIST_CENTRES is not None else f"placeholder, even at {MAX_JOIST_SPACING:.0f} mm max"
    print(f"Joist centres ({source}): " + ", ".join(f"{c:.0f}" for c in joist_centres()))
    print(f"== deck: {len(parts)} parts ==")
    print("Cut list:")
    for m, s, l, q in rows:
        print(f"  {q:3} x {m:10} {s:>7}  {l} mm")
    print("Checks:")
    all_ok = True
    for check, ok, detail in checks(parts) + [existing_check(existing)]:
        status = ok if ok == "TODO" else ("PASS" if ok else "FAIL")
        print(f"  {status:4}  {check}: {detail}")
        all_ok = all_ok and status != "FAIL"
    if not all_ok:
        sys.stdout.flush()  # FreeCADCmd drops unflushed output on sys.exit
        sys.exit(1)


# FreeCADCmd runs a script under its file name ("build"), not "__main__".
if __name__ in ("__main__", "build"):
    main()
