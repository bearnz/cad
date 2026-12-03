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
  bottom. On these 195 mm joists, under 30 mm decking, that puts them 55 mm and
  200 mm below the deck surface, 145 mm apart. The decking thickness is
  approximate, so mark the bolts from the joist, not the deck surface.
- The post's bottom is flush with the bottom of the joist.
- The deck under it follows NZS 3604:2011 section 7.4, and the post is
  positioned as in its Figure 7.10(c).

**Edge trim.** The deck's trim stands 30 mm out from the outer joist, where
the posts go. Cut it away at each post, right back to the joist face, so the
post sits flat on the joist as in Figure 4.8. Each cut is 94 mm wide: the post
plus 2 mm each side (`TRIM_CLEARANCE`, a placeholder). The build prints where
each cut starts and ends, measured from the outside corner of the framing. Add
30 mm to measure from the outside corner of the trim. Between cuts, each length
of trim left needs its own fixings, including the short piece at the corner.
Don't cut until the edge joists are sorted out (below).

With a double joist the bolts go through 186 mm: the post, two 45 mm plies and
two washers. With a nut and two threads showing, that's **M12 x 210** bolts, 20
of them. The build prints M12 x 160 for now, for the single joist that's there:
**don't buy bolts to that length**, because the edges need strengthening first.
The length is rounded up to 10 mm; check what the merchant stocks. Use Type 304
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

## Where it stands

**The edges are single joists.** 4.2.7.2 wants each post bolted to a double
joist. Both outer joists turned out to be one 45 mm timber, so the build fails
on "Posts bolt to a double joist" and exits 1. The doubled timber reported
earlier is a bearer under the joists, 400 mm in from the long edge, and the
posts don't reach it. How to strengthen the edges isn't decided.

**The joists don't block any bolts.** With the measured joists, all ten posts
have a bolt position at their centre. Moving every joist 10 mm either way, the
accuracy of the measurements, doesn't change that for the long run's posts.
With a double joist on both edges the two corner posts' bolts move 8 mm and
12 mm off-centre, away from the corner, because both runs' nuts meet in the
inside corner of the framing.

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
