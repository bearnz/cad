# Deck with balustrade

The [deck](../deck/) and the [balustrade](../balustrade/) (the mitred version)
in one model, with the bolts that fix each post to the deck framing. It builds
both from their own scripts, so a change to either shows up here.

## How the posts attach

From MBIE's *Guidance on Barrier Design* (March 2012), 4.2.7.2 and
Figure 4.8:

- Each 90x90 post is fixed to the **double** joist behind it with **two M12
  bolts**: through the post and both plies, with a 50x50x3 washer under the
  head and the nut. Heads and nuts aren't countersunk.
- One bolt is 25 mm below the top of the joist and the other 25 mm above its
  bottom. On the new 190 mm joists, under 30 mm decking, that puts them 55 mm and
  195 mm below the deck surface, 140 mm apart. The decking thickness is
  approximate, so mark the bolts from the top of the joist, not the deck
  surface.
- The post's bottom is flush with the bottom of the new joist. On the short
  edge the post sits against the old joist, which measures 5 mm deeper.
- The deck under it follows NZS 3604:2011 section 7.4, and the post is
  positioned as in its Figure 7.10(c).

**Edge trim.** The deck's trim stands 30 mm out from the outer joist, where
the posts go. Cut it away at each post, right back to the joist face, so the
post sits flat on the joist as in Figure 4.8. Each cut is 94 mm wide: the post
plus 2 mm each side (`TRIM_CLEARANCE`, a placeholder). The build prints where
each cut starts and ends, measured from the outside corner of the framing. Add
30 mm to measure from the outside corner of the trim. Between cuts, each length
of trim left needs its own fixings, including the short piece at the corner.
Don't cut until the strengthening is confirmed (below). On the long edge the
trim comes off and goes back over the new joist.

With a double joist the bolts go through 186 mm: the post, two 45 mm plies and
two washers. With a nut and two threads showing, that's **M12 x 210** bolts, 20
of them. **Don't buy them yet**: the second joist isn't confirmed. The length is rounded up to 10 mm; check what the merchant stocks. Use Type 304
stainless in treated timber (4.2.7, see the balustrade README).

The nut and inside washer need room on the deck side of the framing.

- **Short edge:** the edge joist runs parallel to the joists, so behind it is
  open.
- **Long edge:** the boundary joist has the joist ends butting into it, and a
  nut can't go where a joist end is.

For each post, the build looks for the bolt position nearest the middle of
the post that leaves the hardware at least 2 mm clear of other framing and
bolts. It moves the bolts at most 15 mm off the post's centre, which keeps
them 30 mm from the side of the post.

## Build

From the repo root:

```powershell
& "C:\Program Files\FreeCAD 1.1\bin\FreeCADCmd.exe" deck_with_balustrade/build.py
```

Writes `out/deck_with_balustrade.FCStd`, `.step` and `_fixings.csv`, the last
with each post's bolt position and trim cut. It prints the same table and the checks: the
runs fit the deck, the posts are flush with the joist bottom and bear on the
framing, the trim clears the posts, every post has a bolt position, the bolts clear the joists, and
nothing else overlaps.

It also writes [MATERIALS.md](MATERIALS.md): the new timber in buying
lengths, and the fixings, worked out from both designs' cut lists. Unlike
`out/`, it's kept in git, so a design change shows up as a change to the
shopping list. The stock lengths, saw cut and spares it assumes are
placeholders at the top of `build.py`.

## Where it stands

**The second joists are proposed, not confirmed.** Both edges are a single
45 mm joist today. The [deck](../deck/) model adds a second one to each, tied in
with screws and nogs. The check "Strengthening agreed by SPAX or an engineer"
prints TODO until `STRENGTHENING_CONFIRMED` is set in `deck/build.py`. A TODO
doesn't fail the build, so **a passing build isn't a go-ahead to build**.

**Everything fits.** All ten posts have a bolt position. Eight are at the post's
centre. The two corner posts' bolts move 8 mm and 12 mm off-centre, away from
the corner, because both runs' nuts meet in the inside corner of the framing.
Moving every joist 10 mm either way, the accuracy of the measurements, still
passes.

The posts are fixed with MBIE's two M12 bolts. SPAX's sheet uses four 10x200
screws per post instead, which isn't modelled. Ask which to use.

## Not checked yet

- **NZS 3604:2011 Figure 7.10(c).** 4.2.7.2 says to position the posts as in
  this figure. Not read: it's in the standard, not the guide. MBIE's
  [barrier guide and updates](https://www.building.govt.nz/building-code-compliance/b-stability/b1-structure/barrier-guide-and-updates)
  page says it shows straps with two M12 x 240 mm coach screws at the joist
  ends and nogs, 140 mm apart vertically. It may say where posts go relative
  to the joist ends and nogs, which could change the approach above. Read it
  before drilling.
- **Edge distances.** Figure 4.8's 25 mm puts each washer's edge flush with
  the top or bottom of the joist. `MIN_BOLT_EDGE_IN_POST` (30 mm) and the
  2 mm clearance aren't from the guide.
- **Hardware sizes.** The head, nut and thread allowance are approximate.
  They are used only for clearances and the bolt length.
- **Spanner room** round the nuts under the deck isn't modelled.

## Tools

Not from the model or the guide: a starting list.

- **Measuring and marking:** tape, pencil, speed and combination squares, a
  1200 mm level and a post level, string line, a sliding bevel for SPAX's 15
  degree screws, and a spacer block for the paling gaps (the widest is 90.5 mm
  against the 100 mm limit).
- **Cutting:** a sliding mitre saw for the cap's 45 degree mitres, a circular
  saw for the posts (it may take a cut from each side) and the filler strip,
  an oscillating multi-tool to cut the trim back at each post in place,
  chisels to clean those cuts, and a handsaw.
- **Drilling and driving:** a drill and an impact driver with the bit the
  SPAX box names, an auger bit for the M12 bolts at least 230 mm long (they
  go through 186 mm; ask the engineer the hole size), pilot bits and a
  countersink.
- **Fastening:** a hammer and nail punch; a socket set with a ratchet and
  extension, and a ring spanner, sized to the nuts you buy (18 or 19 mm for
  M12); clamps, two of them at least 600 mm to hold the new joist to the old;
  props to hold each post plumb while it's drilled and bolted.
- **Taking apart:** a flat pry bar and a nail puller, for the long edge's trim
  and maybe a deck board.
- **Site and safety:** sawhorses, a head torch and knee pads for under the
  deck, safety glasses, hearing protection, gloves, and a P2 mask for treated
  timber dust.
