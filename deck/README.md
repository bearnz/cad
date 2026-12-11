# Deck

The existing deck, modelled so the balustrade can be fitted to it, plus the
joists proposed to strengthen its two balustraded edges. It records what's
there, marks what hasn't been measured, and labels what would be new.

It uses the same coordinates as the balustrade. The origin is the outside
corner where the two balustraded edges meet, the long edge runs along +X, the
short edge along +Y, and z = 0 is the deck surface.

## What it models

| Item | Value | Source |
|---|---|---|
| Size | 6000 x 3000 mm, or 3045 with the new long-edge joist | About 6 m x 3 m, reported |
| Height | Deck surface 960 mm above the ground at its highest | Reported |
| Joists | 195x45, running along the short edge | Measured. About 15 years old; probably 190x45 when new (Josh's view, not checked) |
| Long edge (y = 45) | **Single** 45 mm **boundary joist**, across the joist ends | Checked; first reported doubled |
| Short edge (x = 0) | **Single** 45 mm **edge joist**, parallel to the joists | Checked; first reported doubled |
| Far edges | The far long side is fixed to the house; the far short edge is a single edge joist | Reported. How it's fixed to the house isn't recorded |
| Decking | 90x30 hardwood, running along the long edge, flush with the outside of the existing framing | Thickness measured, 30 mm. Reported hardwood, species unknown; width and gap are placeholders |
| Edge trim | Stands 30 mm out from the outer joist and runs 90 mm down from the deck surface, on both balustraded edges. Nailed on, with no packing behind it, and looks like the decking timber | Size and fixing seen; the length along each edge is assumed to be all of it |
| Joist positions | The side nearest the corner is every 400 mm from the corner | Measured, give or take 10 mm |
| Bearer | Doubled, 95 x 190 mm, under the joists along the long edge, its near side 400 mm in from that (existing) edge | Measured. Drawn as one solid piece the full length |
| Piles | 5 under the bearer, 130 mm square. The first is 560 mm from the outside of the short edge, then 1190 mm clear between each (1320 mm centres), the last near the far end | Measured. Drawn centred under the bearer and down to 960 mm below the deck surface; the ground isn't modelled |
| Blocking | A row along the deck's length, one piece of joist-sized timber in each bay between the joists, 15 in all, staggered: its near side is 1450 mm in from the existing long edge in the bay at the short edge, 1495 mm in the next, and so on alternately | Measured |

The joist names follow MBIE's *Guidance on Barrier Design*, 1.2: a boundary
joist runs across the outer ends of the joists, and an edge joist is the
outermost joist, parallel to the others.

The model leaves out how the far side is fixed to the house, the steps, and
joins in the boards.
None of them touch the balustrade fixings.

## Strengthening the edges (proposed, not confirmed)

MBIE 4.2.7.2 wants a double joist behind the posts, and both edges are single.
The model adapts SPAX's [Timber Construction Application Sheet No. 4](https://www.eboss.co.nz/assets/literature/37359/Boundary-Joist-Technical-Brochure-PS1.pdf)
(July 2020, with a PS1 producer statement), which screws a double boundary
joist to the joist ends and to nogs. SPAX's sheet doesn't cover adding to an
existing deck.

The new joists and nogs are standard 190x45, not the old joists' measured size.
Their tops are level with the old joists' tops, so their bottoms are 5 mm
higher.

| New part | Where |
|---|---|
| Long-edge joist, 5245 mm | Outside the existing boundary joist, so the trim moves out 45 mm |
| Short-edge joist, 2910 mm | Inside the existing edge joist |
| 4 nogs, 310 mm | From the short edge's new joist to the next joist, at 400, 800, 1200 and 2000 mm from the corner (placeholders) |
| Blocking, refitted | The new short-edge joist goes where the first piece of blocking meets the edge joist. Take that piece out, cut it 45 mm shorter and screw it back as a nog, in place of a new one at 1600. The rest of the row stays |
| 48 SPAX 10x200 A4 (316 stainless) countersunk, fully threaded screws | Two through both plies into each joist end and nog (the blocking included), and two into each nog from the next joist: 20 mm from the joist's top and bottom, at 15 degrees, in 6 mm pilot holes at least 150 mm deep. A temporary 180 mm Delta-Seal washer-head screw into each joist end and nog clamps the plies while they go in |
| Filler strip, 45x30, 5245 mm | Over the new long-edge joist, level with the boards |

Confirm with SPAX or an engineer before building, then set
`STRENGTHENING_CONFIRMED`. The questions for them are in the
[engineer brief](../deck_with_balustrade/ENGINEER_BRIEF.md), including:

- whether the existing joist can be one of the pair, and whether the new one can
  go inside it on the short edge;
- the old joists, which measure 195 mm deep (SPAX lists 190 and 240), at 400 mm, give or take 10 (SPAX says
  400 at most), of unknown grade (SPAX says SG8);
- the joists running 400 mm past the bearer, with the barrier's load at the end;
- nog spacing.

Also check on site: whether the fence is in the way of the new long-edge joist,
which runs 41 mm past the end of the balustrade, and whether the new short-edge
joist can be got into place under the boards.

## Build

From the repo root:

```powershell
& "C:\Program Files\FreeCAD 1.1\bin\FreeCADCmd.exe" deck/build.py
```

Writes to `out/`:

- `deck_existing.FCStd` and `.step`: the deck as it is now, with nothing
  proposed, no screw holes, and the trim against the old joist;
- `deck.FCStd` and `.step`: the same deck with the proposed strengthening;
- `deck_cut_list.csv`: every part in `deck.FCStd`.

It prints the joist centres, the cut list and the checks (screws into each
joist, joist spacing, decking cover, doubled edges, and the existing deck's size
and overlaps).

## To measure

- **The house side**: how the far side is fixed to the house (a ledger
  bolted to it, or something else). The engineer may ask.
- **The decking**: board width, the gap, and the species.
