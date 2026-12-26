# Deck with balustrade

The [deck](../deck/) and the [balustrade](../balustrade/) (the mitred version)
in one model, with the bolts that fix each post to the deck framing. It builds
both from their own scripts, so a change to either shows up here.

## How the posts attach

From MBIE's *Guidance on Barrier Design* (March 2012), 4.2.7.2 and
Figure 4.8:

- Each 88x88 post is fixed to the **double** joist behind it with **two M12
  bolts**: through the post and both plies, with a 50x50x3 washer under the
  head and the nut. Heads and nuts aren't countersunk.
- One bolt is 25 mm below the top of the joist and the other 25 mm above its
  bottom. On the new 190 mm joists, under 30 mm decking, that puts them 55 mm and
  195 mm below the deck surface, 140 mm apart. Mark them from the top of the
  joist, not the deck surface, which may not be level.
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

With a double joist the bolts go through 184 mm: the post, two 45 mm plies and
two washers. With a nut and two threads showing, that's **M12 x 200** bolts, 20
of them. **Don't buy them yet**: the second joist isn't confirmed. The length is rounded up to 10 mm; check what the merchant stocks. Use Type 304
stainless or better in treated timber (4.2.7, see the balustrade README); the
bolts priced are 316.

The nut and inside washer need room on the deck side of the framing.

- **Short edge:** the edge joist runs parallel to the joists, so behind it is
  open.
- **Long edge:** the boundary joist has the joist ends butting into it, and a
  nut can't go where a joist end is. The proposed end block goes behind the last
  post, just clear of its nuts.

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
framing, every long-edge post is near one of the new joist's fixings, the last
post leaves no opening over 100 mm to the fence, the trim clears the posts,
every post has a bolt position, the bolts clear the joists, and nothing else
overlaps.

It also writes [MATERIALS.md](MATERIALS.md): the new timber in buying
lengths, and the fixings, worked out from both designs' cut lists, with an
option and price for each from [prices.py](prices.py) and a total. Unlike
`out/`, it's kept in git, so a design or price change shows up as a change to
the shopping list. The saw cut and spares it assumes are placeholders at the
top of `build.py`. It also rewrites this README's Cost and Tools sections,
from the tools in `prices.py`, so both files show the same total.

## Where it stands

**The second joists are proposed, not confirmed.** Both edges are a single
45 mm joist today. The [deck](../deck/) model adds a second one to each, tied in
with screws and nogs. The check "Strengthening agreed by SPAX or an engineer"
prints TODO until `STRENGTHENING_CONFIRMED` is set in `deck/build.py`. A TODO
doesn't fail the build, so **a passing build isn't a go-ahead to build**.
[ENGINEER_BRIEF.md](ENGINEER_BRIEF.md) sets out the questions for whoever
confirms it.

**The fence isn't measured.** It's bolted to the long edge where the new joist
would have carried on, so the joist now stops short of it, with an end block
behind the last post. The fence's position is estimated from photos, so "Fence
measured" prints TODO until `FENCE_MEASURED` is set in `deck/build.py`. See
[what to measure](../deck/README.md#to-measure).

**Everything fits,** with those estimates. All ten posts have a bolt position. Eight are at the post's
centre. The two corner posts' bolts move 9 mm and 12 mm off-centre, away from
the corner, because both runs' nuts meet in the inside corner of the framing.
Moving every joist 10 mm either way, the accuracy of the measurements, still
passes.

The posts are fixed with MBIE's two M12 bolts. SPAX's sheet uses four 10x200 A4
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

<!-- Cost and tools: generated by build.py from prices.py, so edit those, not this. -->

## Cost

Approximate total: **about $4,300** ($4,333.92), if you buy every tool below.

- Materials: $2,845.28, itemised in [MATERIALS.md](MATERIALS.md).
- Tools: $1,488.64, below. Leave out the ones you already own.

Prices from the retailers' websites from 6 to 11 December 2026: PlaceMakers' timber at
its Mt Wellington (Auckland) store, the rest with no store chosen. Don't buy the
materials until the engineer has agreed the strengthening. MATERIALS.md says what's guessed
and what isn't priced.

## Tools

A starting list, not from the model or the guide. Each has one option and its price.
They're mostly from Bunnings, which shows prices without a store. Mitre 10 was checked
for the power tools only, and PlaceMakers and Carters weren't checked for tools.

**$1,488.64 if you have none of them**, $706.00 of that for the 4 power tools. Skip
what you already own, and consider hiring or borrowing the mitre saw.

### Measuring and marking

| Tool | Option | Price | Other prices seen |
|---|---|---|---|
| Tape measure, 8 m | [Stanley 8m Tape Measure](https://www.bunnings.co.nz/stanley-8m-tape-measure_p0680705) | $11.98 | Craftright 8m $2.98 |
| Speed square | [Alf Tools 1 Way Square Speed Square 170mm (special order)](https://www.bunnings.co.nz/alf-tools-1-way-square-speed-square-170mm_p0424963) | $21.95 | Crescent Lufkin 150mm folding $42.90 |
| Combination square | [Craftright 300mm Combination Square](https://www.bunnings.co.nz/craftright-300mm-combination-square_p0919682) | $11.98 | Trojan 300mm $20.48 |
| Level, 1200 mm | [Stanley 1200mm High Impact ABS Resin Spirit Level](https://www.bunnings.co.nz/stanley-1200mm-high-impact-abs-resin-spirit-level_p5660383) | $26.50 | Stabila Type 96 1200mm $147.50 |
| Post level | [Empire Post and Pipe Level](https://www.bunnings.co.nz/empire-post-and-pipe-level_p5663817) | $14.99 |  |
| String line | [Trojan 100m Brickline Pink](https://www.bunnings.co.nz/trojan-100m-brickline-pink_p0777815) | $10.98 |  |
| Guide for SPAX's 15 degree pilot holes | [SPAX Boundary Joist Pre-Drill Guide 15 Degree](https://www.placemakers.co.nz/online/fastenings-general-hardware/fastenings/wood-screws/washer-head/boundary-joist-pre-drill-guide-15-degree/p/4524824) | $131.23 | Sheet No. 4 says to use it. By hand instead: Bunnings Trojan 250mm sliding bevel $19.98. Seen 11 December |
| Spacer block for the paling gaps | An offcut, cut to 90 mm | $0.00 |  |

### Cutting

| Tool | Option | Price | Other prices seen |
|---|---|---|---|
| Sliding mitre saw, for the cap's mitres | [Ozito 2100W 254mm Double Bevel Sliding Mitre Saw SCMS-2125](https://www.bunnings.co.nz/ozito-2100w-254mm-10-corded-double-bevel-sliding-mitre-saw-scms-2125_p6290588) | $299.00 | Bunnings: Ryobi 2000W 254mm $430. Mitre 10: Black+Decker 1500W 216mm slide $269, Tooline $349 |
| Circular saw | [Ryobi 1500W 184mm Corded Circular Saw](https://www.bunnings.co.nz/ryobi-1500w-184mm-corded-circular-saw_p0013549) | $99.00 | Mitre 10: Stanley 1650W 190mm $99.99 |
| Oscillating multi-tool, for the trim cuts | [Ryobi 18V ONE+ Multi-Tool, skin only (uses the drill kit's battery)](https://www.bunnings.co.nz/ryobi-18v-one-multi-tool-skin-only_p1024308) | $99.00 | Mitre 10: Black+Decker 300W corded $79 |
| Chisels | [Craftright Wood Chisel Set, 3 piece](https://www.bunnings.co.nz/craftright-wood-chisel-set-3-piece_p0985355) | $16.95 |  |
| Handsaw | [Bahco 550mm 7TPI Handsaw](https://www.bunnings.co.nz/bahco-550mm-7tpi-handsaw_p0445162) | $16.18 | Irwin 550mm Jack $22.99 |

### Drilling and driving

| Tool | Option | Price | Other prices seen |
|---|---|---|---|
| Drill and impact driver | [Ryobi 18V ONE+ Hammer Drill & Impact Driver Kit (in store only)](https://www.bunnings.co.nz/ryobi-18v-one-hammer-drill-impact-driver-kit_p0539752) | $209.00 | Mitre 10: Stanley V20 2-piece kit $213, DeWALT 18V XR 2-piece $299 |
| Auger bit for the M12 bolts | [Diablo 13 x 445mm Auger Bit](https://www.bunnings.co.nz/diablo-13-x-445mm-auger-bit_p0356847) | $54.87 | Diablo 12 x 445mm $52.38; Sutton 500 x 13mm $83.34. Ask the engineer the hole size |
| T50 bit for the SPAX screws | [SPAX T-Star Plus Driver Bit T-50 35mm Single](https://www.placemakers.co.nz/online/tools/power-tool-accessories/screwdriver-bits/driver-bits/t-star-plus-driver-bit-t-50-35mm-single/p/4524711) | $14.73 | Seen 11 December |
| Drill for SPAX's pilot holes, 6 mm and at least 150 mm deep | [SPAX Boundary Joist Drill Bit 6 x 250mm HSS-G](https://www.placemakers.co.nz/online/fastenings-general-hardware/fastenings/wood-screws/washer-head/boundary-joist-drill-bit-6-x-250mm-hss-g/p/4524825) | $127.67 | Bunnings had no 6 mm wood bit that long. Seen 11 December |
| Pilot drill bits | [Frost 13 Piece Metric HSS Drill Bit Set](https://www.bunnings.co.nz/frost-drill-bit-set-13-pc-metric-hss-92256_p0138452) | $19.73 |  |
| Countersink | [Ryobi 4-Piece Countersink Drill Bit Set](https://www.bunnings.co.nz/ryobi-4-piece-countersink-drill-bit-set_p0525187) | $12.99 |  |

### Fastening

| Tool | Option | Price | Other prices seen |
|---|---|---|---|
| Claw hammer | [Craftright 20oz Solid Claw Hammer](https://www.bunnings.co.nz/craftright-20oz-solid-claw-hammer_p0095320) | $9.98 | Estwing 20oz $83.65 |
| Nail punch | [Trojan 3 Piece Nail Punch Set](https://www.bunnings.co.nz/trojan-3-piece-nail-punch-set_p0423026) | $12.98 |  |
| Spanner for the M12 nuts | [Trojan 19mm Combination Spanner](https://www.bunnings.co.nz/trojan-19mm-combination-spanner_p0715529) | $11.98 | Kincrome 55 piece 1/2" metric socket set $170.95. M12 nuts may be 18 mm: check the nuts first |
| Clamps, 600 mm, two | [Trojan 600 x 120mm F Clamp, two at $27.98](https://www.bunnings.co.nz/trojan-600-x-120mm-f-clamp_p0319703) | $55.96 | IRWIN Pro 600mm $53 each; Craftright 600mm quick-action pair $22.98 |
| Props to hold posts plumb | Offcuts | $0.00 |  |

### Taking apart

| Tool | Option | Price | Other prices seen |
|---|---|---|---|
| Flat pry bar | [Kango 380mm Flat Pry Bar](https://www.bunnings.co.nz/kango-380mm-flat-pry-bar_p0553621) | $33.99 |  |
| Nail puller | [Craftright 30cm Bear Claw Nail Puller](https://www.bunnings.co.nz/craftright-30cm-bear-claw-nail-puller_p5610004) | $18.98 |  |

### Site and safety

| Tool | Option | Price | Other prices seen |
|---|---|---|---|
| Sawhorses | [Craftright Folding Saw Horse, 2 pack](https://www.bunnings.co.nz/craftright-folding-saw-horse-2-pack_p5828526) | $49.00 | ToughBuilt folding $57.88 each |
| Head torch | [Energizer 250lm Headlamp HDL10](https://www.bunnings.co.nz/energizer-250lm-headlamp-hdl10_p0535733) | $25.89 |  |
| Knee pads | [Saxon Knee Pads](https://www.bunnings.co.nz/saxon-knee-pads_p0721381) | $9.28 |  |
| Safety glasses | [Bolle Safety Swift Clear Lens Safety Glasses](https://www.bunnings.co.nz/boll-safety-blue-temples-clear-lens-swift-safety-glasses_p0866014) | $5.90 |  |
| Hearing protection | [Citeco Folding Earmuffs](https://www.bunnings.co.nz/citeco-folding-earmuffs_p0423456) | $20.98 |  |
| Gloves | [Citeco Cut and Impact Resistant Work Gloves](https://www.bunnings.co.nz/citeco-large-grey-cut-and-impact-resistant-work-gloves_p1079269) | $21.00 |  |
| P2 masks, for treated timber dust | [3M Builders P2 Respirator, 3 pack](https://www.bunnings.co.nz/3m-builders-p2-respirator-3-pack_p0278436) | $13.99 |  |

Batteries: the Ryobi multi-tool is sold without one, and runs on the drill
kit's ONE+ batteries. Check the kit comes with a battery and charger before
buying the multi-tool on its own.

<!-- End of the generated cost and tools. -->
