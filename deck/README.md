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
| Long edge (y = 45) | **Single** 45 mm **boundary joist**, across the joist ends | Checked; first reported doubled. A photo from below shows a line along its underside, a split or a join between two boards: not resolved, see [To measure](#to-measure) |
| Short edge (x = 0) | **Single** 45 mm **edge joist**, parallel to the joists | Checked; first reported doubled |
| Far edges | The far long side is fixed to the house; the far short edge is a single edge joist | Reported. How it's fixed to the house isn't recorded |
| Decking | 90x30 hardwood, running along the long edge, flush with the outside of the existing framing | Thickness measured, 30 mm. Reported hardwood, species unknown; width and gap are placeholders |
| Edge trim | Stands 30 mm out from the outer joist and runs 90 mm down from the deck surface, on both balustraded edges. Nailed on, with no packing behind it, and looks like the decking timber | Size and fixing seen. On the long edge it stops at the fence; on the short edge it's assumed to run all the way |
| Fence | Its end post is bolted to the outside of the long edge's boundary joist, 5229 mm from the corner, and stops 210 mm below the deck surface, so it isn't in the ground there. A cover board on its near face, palings along the deck side, and a fixed panel out to the gate | That it's bolted on is confirmed. **Every size and position is estimated from photos** (`FENCE_MEASURED`), and assumes the 5204 mm balustrade run was measured to the cover board. Its bolts, and the rest of the fence, aren't modelled |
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
| Long-edge joist, 5224 mm | Outside the existing boundary joist, so the trim moves out 45 mm. The fence post is bolted where it would carry on, so it stops 5 mm short of the post |
| End block, 450 mm | A short joist behind the last balustrade post, from the boundary joist back over the bearer, for the new long-edge joist's end to screw into. Its position, length and fixing are placeholders |
| Short-edge joist, 2910 mm | Inside the existing edge joist |
| 4 nogs, 310 mm | From the short edge's new joist to the next joist, at 400, 800, 1200 and 2000 mm from the corner (placeholders) |
| Blocking, refitted | The new short-edge joist goes where the first piece of blocking meets the edge joist. Take that piece out, cut it 45 mm shorter and screw it back as a nog, in place of a new one at 1600. The rest of the row stays |
| 48 SPAX 10x200 A4 (316 stainless) countersunk, fully threaded screws | Two through both plies into each joist end, the end block and each nog (the blocking included), and two into each nog from the next joist: 20 mm from the joist's top and bottom, at 15 degrees, in 6 mm pilot holes at least 150 mm deep. A temporary 180 mm Delta-Seal washer-head screw into each of them clamps the plies while they go in |
| Filler strip, 45x30, 5224 mm | Over the new long-edge joist, level with the boards. The boards are grooved on top, so a smooth strip would look different |

**Why the end block.** Stopped at the fence, the new long-edge joist can't be
screwed to the joist at 5222 mm, whose end is right by its own end. Its last
fixing would then be the joist at 4822 mm, about 340 mm short of the middle of
the last balustrade post, which would be bolted to a loose end. The combined
build checks that every long-edge post is within 200 mm of a fixing, half the
joist spacing. That limit isn't from SPAX or MBIE.

Confirm with SPAX or an engineer before building, then set
`STRENGTHENING_CONFIRMED`. The questions for them are in the
[engineer brief](../deck_with_balustrade/ENGINEER_BRIEF.md), including:

- whether the existing joist can be one of the pair, and whether the new one can
  go inside it on the short edge;
- the old joists, which measure 195 mm deep (SPAX lists 190 and 240), at 400 mm, give or take 10 (SPAX says
  400 at most), of unknown grade (SPAX says SG8);
- the joists running 400 mm past the bearer, with the barrier's load at the end;
- the fence, which is bolted to the same boundary joist, and how to support the
  new joist's end beside it;
- nog spacing.

Also check on site whether the new short-edge joist and the end block can be got
into place under the boards.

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

It prints the joist centres, the cut list and the checks (the new long-edge
joist's fixings and its clearance from the fence, joist spacing, decking cover,
doubled edges, and the existing deck's size and overlaps). "Fence measured"
prints TODO until `FENCE_MEASURED` is set.

## To measure

- **The long edge's boundary joist, from below. Do this first**: it could change
  the strengthening. How wide is its whole underside? Does a thin blade go into
  the line along it, and how deep? Is the wood nearby soft? About 90 mm wide
  means the edge is already doubled; 45 mm means the line is a split.
- **The fence**: from the deck's outside corner to the near face of the fence
  post, below the cover board, and whether the 5204 mm run was measured to the
  post or to the board. Then the post's size, how far below the deck it ends,
  and the height of the cover board's top above the deck. Put them in
  `deck/build.py` and set `FENCE_MEASURED`.
- **The deck's height.** 960 mm is reported. A barrier is required where someone
  could fall 1 m or more.
- **The house side**: how the far side is fixed to the house (a ledger
  bolted to it, or something else). The engineer may ask.
- **The decking**: board width, the gap, and the species.
