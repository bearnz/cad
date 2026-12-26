# Brief for the engineer

A timber balustrade is to be added to two edges of an existing deck. The
barrier design follows MBIE's house timber barrier, which needs a double joist
behind the posts. Both edges are a single joist, so we propose adding a second
one to each. We'd like an engineer (or SPAX's technical team) to agree that
strengthening, or say what to do instead, before anything is bought or cut.

The questions are in [What we're asking](#what-were-asking). The sections
before them set out what's there and what's proposed. All dimensions are in
millimetres and come from the parametric model in this repo. Each is marked as
measured, reported (by the owner, not measured), estimated from photos or a
placeholder.

## Before sending

To fill in or attach. They're left out of this file because the repo is public.

- The measurements still marked "estimated from photos": the fence, and the line
  under the boundary joist. See [what to measure](../deck/README.md#to-measure).
- Site address and the owner's contact details.
- Photos of the framing behind both edges, the bearer and its piles, the
  joist ends on the long edge, the fence post and its bolts, the line along the
  underside of the boundary joist, and how the far side is fixed to the house.
- The model as STEP files: `out/deck_existing.step` (the deck as it is) and
  `out/deck_with_balustrade.step` (with the strengthening and balustrade),
  written by `deck/build.py` and `deck_with_balustrade/build.py`. Any CAD
  viewer opens them.

## The barrier

- **Why:** to keep small children from falling off the deck. The deck surface
  is at most 960 mm above flat ground (reported), so under F4 a barrier isn't
  required. This one is voluntary.
- **Design:** MBIE's *Guidance on Barrier Design* (March 2012), 4.2.7: 90x90
  posts at 1000 mm centres at most, 90x45 top and bottom rails, vertical
  palings and a 140x45 cap. The barrier is 1000 mm high, with no opening over
  100 mm.
- **Runs:** 5204 mm along the long edge (7 posts, 842 mm centres) and 1839 mm
  along the short edge (3 posts, 843 mm centres), meeting at an outside corner.
  The two corner posts are each set back 64 mm from the corner, and the caps
  meet over them on a 45° mitre, supported by a block of post between them.
- **Departs from 4.2.7:** 75x25 palings instead of 125x25, at 91 mm gaps,
  and 88x88 posts instead of 90x90.
- **Post fixing,** as 4.2.7.2 and Figure 4.8: each post bolted to the outside
  face of the double joist with two M12 bolts through the post and both plies,
  with 50x50x3 washers under the head and nut. The bolts are 25 mm below the
  top and 25 mm above the bottom of the new 190 mm joist, 140 mm apart, and the
  post's bottom is flush with that joist's bottom. Grip 184 mm, so M12 x 200
  bolts, 20 in all.
- **Bolt positions:** at the post's centre, except the two corner posts, whose
  bolts move 9 mm (long edge) and 12 mm (short edge) away from the corner so
  their nuts clear each other inside the corner. No bolt centre is closer than
  30 mm to the side of its post.

## The existing deck

About 15 years old (reported). Consent and design records for it aren't known.

| Item | Value | Status |
|---|---|---|
| Size | About 6000 x 3000 | Reported |
| Height | Deck surface 960 above the ground at its highest | Reported |
| Joists | 195x45, at 400 centres from the corner, running across the deck (parallel to the short edge) | Measured, give or take 10 mm. Grade and treatment unknown |
| Long edge | A **single** 45 mm boundary joist across the joist ends | Measured. A line runs along its underside, a split or a join between two boards: not resolved |
| Fence | An existing timber fence takes up the long edge's last 0.8 m. Its end post is **bolted to the outside of the same boundary joist**, about 5229 from the corner, and stops about 210 below the deck surface, so it isn't in the ground there. A gate is beside it | Bolted on: confirmed. Position and sizes: estimated from photos. How far the rest of the fence relies on the deck isn't known |
| Short edge | A **single** 45 mm edge joist, parallel to the joists | Measured |
| Bearer | Doubled, 95x190, along the long edge under the joists. Its near side is 400 in from the outside of the long edge, so the joists run about 400 past it to the boundary joist | Measured |
| Piles under the bearer | 5, 130 square. The first is 560 from the short edge, then 1190 clear between each (1320 centres), the last near the far end | Measured |
| Far side | Fixed to the house | Reported. How isn't recorded |
| Blocking | A staggered row along the deck's length, one joist-sized piece in each bay, its near side alternately 1450 and 1495 in from the long edge | Measured |
| Decking | Hardwood, 30 thick, running along the long edge | Thickness measured; species unknown |
| Edge trim | 30 thick, 90 deep, on the outside of both edges, nailed, with no packing behind it. On the long edge it stops at the fence | Measured. Cut away at each post so the post bears on the joist |

## The proposed strengthening

Adapted from SPAX's
[Timber Construction Application Sheet No. 4](https://www.eboss.co.nz/assets/literature/37359/Boundary-Joist-Technical-Brochure-PS1.pdf)
(July 2020), which screws a double boundary joist to the joist ends and to
nogs. That sheet is for new decks, not for adding to an existing one.

| New part | Size | Where |
|---|---|---|
| Long-edge joist | 190x45 SG8 H3.2, 5224 long | Outside the existing boundary joist, across the joist ends, stopping 5 short of the fence post. It moves the deck's edge out 45 mm; a 45x30 filler strip covers it, level with the decking |
| End block | 190x45 SG8 H3.2, 450 long | Behind the last long-edge post, parallel to the joists, its centre 5110 from the corner: from the boundary joist back over the bearer. The new long-edge joist's end screws into it. Its position, length and own fixing are placeholders |
| Short-edge joist | 190x45 SG8 H3.2, 2910 long | Inside the existing edge joist, between it and the first joist |
| Nogs | 190x45, 310 long, 4 of them | From the short edge's new joist to the first joist, at 400, 800, 1200 and 2000 from the corner (placeholders) |
| Existing blocking | First piece refitted | The new short-edge joist goes where the first piece of blocking meets the edge joist, so that piece comes out, is cut 45 shorter, and goes back as a nog at 1517 (its centre), screwed like the others |
| Screws | SPAX 10x200 A4 (316 stainless) countersunk, fully threaded, 48 of them, as the sheet lists | Two through both plies into the end of each of the first 12 joists, of the short edge's new joist and of the end block, and into each nog; and two into each nog from the far side of the first joist. Each 20 from the top and bottom of the new joist, angled 15° towards its middle, in 6 mm pilot holes at least 150 deep |
| Clamp screws | SPAX 180 Delta-Seal washer head, temporary | One into the middle of each joist end and the end block, and two into each nog to pull the plies together while the A4 screws go in, then taken out, as the sheet describes |

The new joists' tops are level with the old joists', so their bottoms sit 5 mm
higher (190 against 195).

## What we're asking

Most important first.

1. **Can each existing single joist be one ply of the double joist** that
   4.2.7.2 asks for, with the new ply added as above: outside the boundary
   joist on the long edge, and inside the edge joist on the short edge?
2. **The cantilever on the long edge.** The joists run about 400 mm past the
   bearer to the boundary joist, and the long edge's posts bolt to that
   boundary joist. Is that acceptable with the barrier's load at the end, or
   does it need more support?
3. **The fence.** It's bolted to the same boundary joist as the long edge's
   posts would be.
   - Can that joist carry both? Should the balustrade be tied to the fence at
     all, or kept separate with no opening over 100 mm?
   - The new long-edge joist has to stop at the fence post, so it can't be
     screwed to the joist there. Without the end block, its last fixing would be
     about 340 mm short of the middle of the last post. Is the end block the
     right answer, and how should it be fixed? The alternative is to unbolt the
     fence, run the new joist past, and refit the fence 45 mm further out.
4. **The line along the underside of the boundary joist.** If it's a split, does
   the joist need replacing or repairing before anything is bolted to it?
5. **The existing deck.** 4.2.7 assumes a deck built to NZS 3604:2011
   clause 7.4. This one's design and consent aren't known, and its joists are
   195x45 of unknown grade at 400 ± 10 mm centres. SPAX's sheet lists 190 or
   240 deep, SG8, at 400 at most. Is anything else needed to rely on it? The
   bearer, its piles and the blocking are measured (above). The far side is
   fixed to the house; how isn't recorded.
6. **Bolts or screws for the posts.** The model uses MBIE's two M12 bolts per
   post. SPAX's sheet fixes each post with four 10x200 screws instead. Which
   should be used? If bolts, what hole size?
7. **Where the posts land.** The posts are spaced for the barrier, not the
   joists, so on the long edge they don't line up with the joist ends. Each
   post's bolts are placed where their nuts clear the joist ends behind.
   4.2.7.2 says to position posts as in NZS 3604 Figure 7.10(c), which we
   haven't read. Does the layout need to change?
8. **The short edge's nogs:** their spacing (placeholders) and fixing, and
   whether the first piece of the existing blocking can be refitted as one of
   them.
9. **Post size.** 4.2.7 has 90x90 posts, but SG8 posts are sold 88x88, so the
   design uses 88x88. The corner posts' bolts end up 35 mm (long edge) and
   32 mm (short edge) from the post's side. Acceptable?
10. **The palings.** 75x25 rather than 4.2.7's 125x25, so 4.2.7 no longer
    covers the infill's strength. The
    [balustrade README](../balustrade/README.md#rules-it-is-built-to) has a
    rough comparison. Since the barrier is voluntary, does the infill need to
    meet the B1 barrier loads, or is this acceptable as it is?
11. **The corner.** Each cap runs about 178 mm past its corner post to the
    mitre, carried by the block between the two posts. Is a screwed block
    enough, and with what screws?

## What would help back

- Whether the strengthening can go ahead as proposed, or what to change.
- Anything to measure or open up on site first.
- Whether you'd provide a producer statement (PS1) or similar for it, and
  whether a site visit is needed.

## More detail

- [deck/README.md](../deck/README.md): the existing deck and the strengthening.
- [balustrade/README.md](../balustrade/README.md): the barrier and the rules
  it's built to.
- [README.md](README.md): how the posts attach, and what isn't checked yet.
- [MATERIALS.md](MATERIALS.md): the parts and fixings, with what's been found
  to buy.
