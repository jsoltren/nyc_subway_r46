# R46 research notes

Findings behind `r46.scad`. First pass and second pass both 2026-12-28. Heights are above top of
rail (ATR); "from the anticlimber" means from the platform tip at the No. 1 (cab) end.
HO conversion: mm = inches x 25.4 / 87.1.

Confidence: **D** dimensioned on the NYCT datasheet, **d** scaled from its drawing,
**M** measured from photos (approximate), **G** guess or simplification.

## NYCT datasheet (D) [4]
"R46 (BMT/IND)", from *Revenue & Non-Revenue Car Drawings*. This replaced most earlier estimates.

| Item | Prototype | First model used |
|---|---|---|
| Length over anticlimbers | 74' 8-1/2" (896.5") | same |
| Body length | 73' 3" (879"), so platforms project 8.75" per end | 2.5" |
| Body width | 9' 9" at the belt, 9' 0" at the eaves | 117.5" |
| Width over thresholds | 10' 0" | same |
| Height | 12' 1-1/2" (145.5") | 145" |
| Floor height | 3' 10" (B car 3' 9-1/2") | 45" |
| Side door opening | 4' 2" x 6' 3" | 50" x 77" |
| Door spacing | 18' 2-1/4" (218.25") | 218", estimated from photos |
| Door 1 / door 4 center to body end | 10' 9-3/4" (No. 1 end) / 7' 10-1/2" (No. 2 end) | 130.5" / 107" |
| Truck centers | 54' 0" | same, recalled |
| Truck wheelbase | 6' 10" | same, recalled |

The door figures add up exactly: 129.75 + 3 x 218.25 + 94.5 = 879. A and B cars share the layout.

Also from the sheet: two Trane 10-ton AC units per car; trucks are Buckeye "C.S.F. equalizer bar"
(the original Rockwell air-suspension trucks were replaced); 5x9 SKF roller journals.

**Warning:** the side elevation is not drawn to scale lengthwise. Doors, windows and wheels are about 1.2x
too wide for the spacing between them. Use its dimensions and its heights, not scaled lengths.
Heights scaled from it (d): skirt bottom 34", apron 39", drip rail about 125", window glass
85-117", eave corner 134", rib groups 45-56" and 70-81", wheels 34-35" diameter.

## Side positions (M)
The known door centers calibrate perspective, so positions along the side can be read from oblique photos.
Two photos, 6144 [d] and 5710 [f], fit the doors to within 1.5 px and agree with each other:

| Item | 6144 | 5710 | Used |
|---|---|---|---|
| Bonnet joint | 30" | 28" | 30" |
| Cab window, over frame | 31-57" | 30-56" | center 44" |
| MTA roundel center | 83" | 82" | (decal) |
| Number plate center | 173" | 172" | (decal) |
| Window centers | 248, 467, 689" | 250, 468, 685" | midway between doors |
| Window width, over frame | 65" | 68" | 62" |

62" comes from the square-on photos [g] [h]: frame aspect 1.71 on a height of about 36".

## Side windows (M) [d] [f] [g] [h]
- Two of the three windows per side have a bar about two-thirds of the way up (107" ATR).
- The third is the destination sign: one clear pane, with an opaque sign box behind the top 40%.
- **Signs are diagonally opposite.** With the cab on the left the sign window is nearest the cab
  (5684, 6144); with the cab on the right it is farthest from it (5710, and the datasheet).

## Ends
- **Front (M, d):** face bowed in plan, about 8" from center to window edge. Forehead starts just above the
  windows (127") and curves back about 25" to full roof height. Roof is a true arc, 12" rise over 9'.
- **Blind end (M, d) [i] [j]:** same bowed plan, but the end wall runs higher (133") before a tighter curve.
  Storm door sits back 10" in its opening [u] [w] (see below).
- **Blind-end handles (M) [u] [w]:** a camera was fitted to each photo from the side doors, windows and mouldings (typical error
  1.5 pixels in [w], 4 in [u]). Left and right as seen by someone facing that end. Inches off center and ATR:

  | Part | [w] | [u] | Model |
  |---|---|---|---|
  | Grab rail, left of the door only: feet | 19 off; 76.7 and 93.5 | 19 off; 77.1 and 94.7 | relief 20.2 off, 77.3 to 94.3 |
  | Brackets above and below it | 99.5, 70.3 | 101.8, 73.9 | 100, 71.5 |
  | Three chain brackets, right of the door | 18.5 off; 75.0, 87.1, 98.9 | 17.8 off; 75.7, 87.8, 100.2 | 19.3 off; 75.3, 87.5, 99.5 |
  | Upright pull handle on the storm door, near its left edge | 12 off, 75.8 to 80.7 | 13.6 off, 75.7 to 83 | 12.5 off, 75.75 to 82.25 |
  | Recess of the storm door | 10.1" | 8.9" to 10.2" | 10" |

  The model had a grab rail on both sides and no handle on the door. Both photos show the No. 2 end of an A car; the B car's two
  ends are identical to it (confirmed by the owner of this model), so the handles are on the viewer's left at each. Left out: the three chains with their
  center strap, and the thin rod beside the grab rail that they hook onto.
- The same fits put the top of the end door opening near 124" ATR, where the model has 129.7". Not changed: it needs a better photo.
- **Platform (M) [k] [l]:** about 48" wide, front edge bowed (about 60" radius), three flanges, tread-plate
  top with slightly lower pads at each side. Same at both ends.
- Mouldings wrap the bonnet at 54.7" and 74". Three hose brackets per corner at about 52", 70" and 93".
- Lamps 29.5" and 42" off center, 66.3" ATR. Lamp handrail and door grab rail on the operator's side only.

## Roof (M) [f] [j] [m]
Smooth stainless with no center hatch. The AC shows only as one near-square louvred grille on each
roof shoulder, just behind each bonnet: about 26" x 18", four per car. The first model's center hatch
and lengthwise roof ribs were wrong. The far-side grilles are inferred: every photographed shoulder has one.

## Car numbers and the 6195 set
Numbers from the 1990-92 overhaul, still in use in 1992 [3]: 5482-6205 run in 4-car A-B-B-A sets,
6206-6207 is an A-B pair, 6208-6258 (even only) are A-A pairs. Even numbers have cabs (A), odd numbers
are blind (B); the datasheet [4] says the same. The lowest number of a set divides by 2 but not by 4.
- 6195 is therefore a B car, in the set **6194 (A) - 6195 (B) - 6197 (B) - 6196 (A)**. The odd-looking order
  is right: the numbers follow the cars' types, so the last car is 6196, not 6197.
- Photos agree: cabs on 5684, 5710, 6144; blind ends on 6153 and 6207.

## Paper sides and front
- Markings follow the 2021 paper model (MTA roundel, flag), at the maker's request. They are later than
  the 1992 numbering: the roundel dates from the mid 1990s, the flags from after 2001.
- Positions come from `r46.scad` and the table above, not from the 2021 sheets, whose doors are about
  6% further apart (roughly 231" against 218.25").
- Everything is unrolled along the shell surface. The front paper wraps the tight corner and meets the
  side paper 3" behind it. The body narrows upward, so that seam leans; the side papers are 0.37 mm
  longer per end at the top than the bottom.
- Second number plate (835" from the No. 1 anticlimber) and flag position are approximate (M).
- Checked against sliced STLs at three heights: paper lengths match the shell surface within 0.03 mm,
  before paper thickness. Slots match the thresholds within 0.1" (0.03 mm). Not checked: a real print and glue-up.
- The roof grilles and recessed blind-end doors are the detailed shell's own parts, but these doors have no window,
  so that a decal can go on them. The grilles are on the roof shoulder, above the top edge of the side paper.
- End door decals: size and window from the detailed shell. The pull handle follows
  [u] and [w], see "Ends".
- The plain shells pass the same chassis, insertion and joint checks as the detailed ones.

## Waterslide decals
- **Front route sign (M) [a]** and photos of a W and an S train: circle about 17" across, centered about 104" ATR. Yellow routes have a black letter. The real sign
  box shows faintly inside the dark glass; the decal is plain black.
- **Side signs (M) [g] [h]:** dot matrix LCDs, not LEDs: black dots on lit yellow. A tile for the route, about 3.9" x 6.4", then a strip about 37" x 3.5" with room for
  15 characters of 5 x 7 dots, both off center toward the viewer's right. Shorter texts are centered.
- [h] shows BROADWAY LOCAL on a W, and a 2018 photo shows it on an R, so all the signs say that. [g] shows that they can also give the destination.
- Flag and roundel: the same art and positions as the paper sides.
- Checked on the STLs: the medium front decal has 0.2 mm all round at every height, measured along the curved floor of the recess; the sign boxes are 16.77 mm wide
  and the decals 16.37; nothing raised under the logos, numbers or flags. Not checked: a real print.

## Interior
**Layout (D):** NYCT Operations Planning published a gridded floor plan of the 75' car [7]. It is generic, and its
No. 2 end (locker, crosswise pair, 2 seats each side) is **wrong for the R46**: photo [x] of car 5617 shows a "2" on the end wall and
3 seats along the side wall right up to it, with no locker or crosswise pair, and the owner of this model confirms 3 and 3 at that end of both cars.
From the No. 2 end: 3 seats each side, door; then three bays, each side having 3 along the wall, 2+2 crosswise back to back, 3 along the wall; 2 seats each side; full-width cab.
- That counts to 6 + 60 + 4 = **70** seats, the datasheet's A car figure. The plan's 8 center stanchions also
  match the datasheet. The plan is schematic lengthwise, so seats are placed from the real door positions.
- **B car, 76 seats:** no plan found. At the No. 1 end, 3 along the wall plus a pair against the end wall, on each
  side, gives exactly the 6 extra seats. Photo [q] shows that arrangement, and [r] (car 5839) shows pairs on
  both sides of an end door.
- **Cab (M):** full width [8]; the exterior photos show cab windows on both sides. Bulkhead is wood grain with
  the car number [s]. Its position (about 5' 7" behind the body end) is what two seats leave behind door 1.
  The rest is from videos; see the next section.
- **Seats (M) [n] [o] [p]:** fiberglass buckets with raised dividers, wood-grain windscreens with a rounded lower corner.
- **Colors, for painting:** orange and yellow seats with beige edges, beige walls, dark wood-grain windscreens and
  bulkhead, dark speckled floor, stainless poles.

| Simplification | Why |
|---|---|
| Tray is only 98.8" wide | clears the shell's 1.3 mm walls, ledges and collar; the aisle is narrower than on the real car |
| Seat pitch 17", 15.4" at the No. 2 end | keeps the benches clear of the screw blocks |
| Seats have solid 45 degree bases; the real ones are cantilevered | prints without supports |
| Floor is 0.5 mm (1.7") high | the tray lies on the chassis floor |
| B car, No. 1 end: the pairs are 0.5" further from the end wall than first drawn | clears the 10" door recess |
| Overhead rails and seat-end poles left out | too thin; for lights and ads see Ceiling |

### Cab, from videos
Three videos supplied for this project (not in the repository): [v1] car 6192, through the bulkhead door with its
window out; [v2] car 6088, inside the cab; [v3] car 6252, over the operator's shoulder (from about 16:00).
Nothing in them gives a dimension directly. Sizes are estimated by proportion against the doors (77" bulkhead
door, 32" wide) and windshield sill (38" above the floor), so expect errors of a few inches.

| Feature | Seen in | Modelled as |
|---|---|---|
| Bulkhead door, center, stainless, rounded window | v1 | 32 x 77", window 22 x 30", 38-68" above the floor |
| Bulkhead, passenger side: ad frame each side, latch and car number plate on the operator's side | v1 | raised outlines |
| Console, operator's side: steep upper slope, shallow lower slope, buttons, two square key switches, air gauge | v1 v2 v3 | 38" high at the back, 30" at the front lip |
| Master controller: box with a round drum and crank handle, on the right part of the console | v1 v2 v3 | 12" square, handle to the right, solid down to the console for printing |
| Two green signal lights with the speedometer between them, on the windshield sill | v1 v2 v3 | three blocks |
| Under the console: narrow pedestal at the left, deeper box at the right | v1 | solid |
| Other side: no desk. A flat panel closes off the route sign compartment | v1 | 78" high, two panel seams |
| Hand brake: stand beside the storm door, long lever toward the car side | v1 | stand on the tray, lever in relief on the panel |
| Operator's seat: dark red-brown vinyl cushion | v1 | cushion and back; the pedestal is a guess (G) |

- **Open floor, full width:** the project owner has been in this cab. Across from the operator there is only empty
  space, so the conductor can walk to the other side. An earlier version had a partition and a low box there. That was a
  misreading of [v1], which shows a yellow panel and a box at a steep angle at the left edge of the door window.
  What they are is not known, and they are left out.
- The cab side of the bulkhead is not shown in the videos, and is left plain.
- Left out: the announcement panel, notice and intercom on the corner post, door handles, wiper, radio.
- **Colors:** cream walls and console body, black console top, bare metal controller lid, stainless doors,
  yellow brake lever, grey-brown floor.
- [v3] was filmed in August 2018 and the others are undated, so some fittings, such as the digital speedometer,
  may be later than 1992.

Checked in software, A and B cars: tray and corner pieces against detailed shell, shell halves and chassis when assembled,
and the shell lowered over the tray in 15 steps: no contact. In place, they also clear the paper shells. Two controls (tray widened to 14.8 mm half width;
corner pieces lowered into the blocks) were both reported as collisions. All six STLs are closed, with five
separate solids per car (three per half). No underside is flatter than 45 degrees except small lips of about 1 mm
and the 4 mm top of the bulkhead window. An interior test-printed on the X1C with the 0.4 mm nozzle came out very well; the cutouts at the middle doors are newer than that print.
Sliced for the 0.4: of the section of all parts thinner than about 0.5 mm, 1% gets no plastic with Arachne walls and 11-12% with Classic ones, mostly at the 0.3 mm seat dividers.

## Screw mounts at the doors (M)
Not on the real car. A printed car held only at its ends twisted easily until the glue set, so the shell now also has a screw block behind two of the middle
doors, an idea from the LIRR M3 model. Each is 12 x 3.5 mm, from the inside of the door leaf inward, and its top is 7.5 mm below the door windows.
- **Position:** the M3 has all its screws 12.4 mm from the center line. Here equipment hangs under three of the four middle doorways, and moving it would spoil its measured
  positions. So the screws moved (`mid_scr`): 6.6 mm out at the second door on the left, inboard of the air tank, and 11.8 mm at the third on the right, in the open.
  That is one on each side, diagonally across the car.
- **Two, not four.** For a day there were also screws at the third door on the left, through a 5.6 mm hole up the large cabinet, and at the second on the right, where the hole cut into boxes R4
  and R5. They spoiled the look of the underside and were taken out, with their blocks and the cutouts for them.
- **Interior:** the tray is cut out around the blocks with 0.25 mm to spare. The floor is 17.6 mm wide at the second doors and 22.8 mm at the third; the windscreens and seats are untouched.
- **Flat shells:** two more screw holes in the solid body.
- **Checked in software,** A and B: chassis and screws in place, chassis going in, and the tray going in at 15 heights in the detailed shell; and a way in from below for a 5 mm screw head and a
  screwdriver as wide (`check_screws`). No contact. As a control, an 8 mm head hits the air tank; 6.5 still passes, so there is room to spare. The other shells have the same blocks as with four
  screws, less two; those were checked with four.
- **Not checked:** how much stiffer the car gets, and whether two are enough. That needs a print.

## Underfloor equipment (M)
The first chassis had invented boxes. This one is measured from side photos: camera position solved from the door
sills, door tops and ribs at known places, then each item located on a plane 46-54" from the center line.

| Photo | Side seen | Fit error (rms) |
|---|---|---|
| 6062, 14th Street [nycsubway 158349] | A, left | 6.2 px |
| 5624, "R46 Q at West 8th" | A, right | 2.7 px |
| 681, 50th Street [nycsubway 119450] | B, right | 3.1 px (18 px if turned end for end) |
| "An A train in Broad Channel" | A, left; B behind it | 1.7 px; 0.9 px |

- Check: a truck journal in the 6062 photo came out at 731" from the No. 1 end, where the datasheet puts it. In the 5624
  photo the same check was up to about 10" off, so take 10" as the error. Heights are weaker still: that journal
  came out about 5" low.
- Left, front to rear: small box, air tank, two grid banks, large gray cabinet, black cabinet, narrow cabinet, small cylinder.
- Right, front to rear: two cabinets, round fittings, small box, red box with a stub below, two grid banks, gray cabinet.
- **A and B look alike.** 681 (B) has the same right side as the A cars, and the B car behind 5710 has the same tank,
  grids and cabinet on its left. So one chassis serves both.
- **They cannot be identical.** The datasheet [4] gives A cars the battery and static converter, B cars the compressor. It
  does not say where, and no photo settled it.
- Positions and evidence for each item: `docs/chassis_labels.pdf`.

## Trucks (M)
From frames 20302 (6062 photo) and 19325 ("Minor Derailment in Brooklyn", Wikimedia Commons), and the 5710 photo: deep top
rail, arch over each journal box, slanted pedestal webs, coil springs, shoe beam hung between the journal boxes, conduit along
the rail. The inboard end has a long horn sloping down; the outboard end a short flat one. The coil positions (19" either side of
center) are rough. The frame top is 32" instead of about 33" so that the truck can turn under the skirt.

**`truck_clip`:** the same sideframes, without the cups for pointed axles. The real truck's bearings are in the sideframes; here they are on two plates between the
wheels, which hardly show. They are the bearings of the LIRR M3 model (github.com/jsoltren/lirr_mnr_m3, as of December 30, 2026): bore 0.3 mm over the 3.6 mm axle,
mouth 0.32 mm under it for 0.25 mm of height. `wheels_solid` and `wheels_hollow` are that model's `wheels` and `wheels_hollow`, vertex for vertex.
- The plates, the bolster and the motors reach up to the top of the sideframes, 2 mm under the chassis, so that upside down everything but the center plate
  stands on the bed. Bambu Studio finds no floating regions, and bridges the center plate straight across.
- Checked in software, with controls that collide: axles turn free in the bearings; the wheelsets come in from below without touching anything but the clips; trucks
  with either wheelset, screw heads included, swing 12 degrees each way clear of chassis and shell, A and B (`check_clip`, `check_clip_in`, `check_swing` with
  `gear="solid"` or `"hollow"`, `check_glue`).
- Not checked: a real print, how the clips feel. The M3's first clips (0.23 mm, a sharp edge) were too loose in print.

## Guesses and simplifications (G)
- Most underfloor boxes are not identified, and their depth toward the center of the car is a guess.
- Truck: one part for both ends; the taller outer leg of the cab-end truck is left out. Traction motors are guessed.
- Rib count and pitch are adjusted for printability (4 per group).
- Omitted: safety chains, hoses, wipers, tread-plate texture.

## Wheels
Real wheels measure about 34" on the datasheet drawing. Nearest common HO size is 33" (9.6 mm).
Axle lengths vary by maker: a retailer lists Kadee #520 [5] at 1.018", InterMountain [6] lists 1.006".
Neither has been tried in the printed truck.

## Ceiling
**Section (M) [t]:** measured from one photo looking almost straight down the car. All lines along the car meet at one point (15 lines,
within 8 pixels). Scale is from the bottom of the window glass (85" ATR), checked against two poles from floor to ceiling, which
agree within 0.1". Eye height comes out at 106.7", level with the window bars, as the photo shows.

| Item | Measured | Model |
|---|---|---|
| Main ceiling, ATR | 136.5" +/- 1.5" | 135" |
| Light strip, half width | 4.8" | not shown |
| Air diffuser slots, from center | 13" to 19" | not shown |
| Coves start, from center | about 39" | 39" |
| Lower ceiling at the ends, ATR | about 130" (from [v4], rougher) | 130" |

**Layout [v4] [t]:** the light strip is in lengths of about 97"; six fit between the two ends. The coves carry advertisement cards with a
continuous lamp strip below them. Just before the last door the ceiling drops, behind a curved panel, to a plain flat one with no center
light. [v4] shows this clearly at the No. 1 end of a B car, and in the distance at the No. 2 end. In the A car's cab it is assumed (G).
- The ceiling is part of the detailed shell, solid up to the roof. Its middle is printed as a bridge, so it is plain: anything raised or
  engraved there would sag. The coves only have the seams between the cards, as a groove for the lamps would need supports.
- Simplified: flat instead of slightly arched, flat coves instead of curved ones. Overhead
  rails and the vertical poles on the seat backs are still left out.

## Seating, checked against video [v4]
Car 5981, a B car, filmed walking from near the No. 2 end to the No. 1 end (its end panel carries a "1") and part of the way back.

| Part of the car | In the video | Model |
|---|---|---|
| Each of the three bays, both sides | 3 along the wall, 2+2 crosswise back to back, 3 along the wall | same |
| B car, No. 1 end, both sides | 3 along the wall, and a pair against the end wall beside the door | same: this was inferred before, now confirmed |
| Windscreen at each side of every door | yes, wood grain, rounded lower corner | same |
| No. 2 end: 3 along each wall | too far away to make out | from photo [x], both cars |
| Center poles | staggered about 8.5" to either side of the center line, also in [t] | same, moved to match; see below |

The video says nothing about A cars; their layout still rests on [7].

**Center poles (M) [v4] [t]:** fitted to where the poles meet the floor in two video frames and the photo, taking the camera height
as 62" above the floor. All three fit best with the poles 51-52" from the middle of the nearest door (within 1 pixel), and give a
stagger of 8.0", 9.1" and 8.4". The model has 52" and 8.5".
- Facing the No. 1 end, the first pole is on the center line 29" outside the end door; the next five go left, right, left, right, left.
- The 29" is the older estimate: the pictures fit 20" to 40" about equally well.
- Poles 7 and 8, at the No. 2 end, continue the pattern (G), and the A car is taken to be the same (G).

## Model engineering choices
| Item | Value |
|---|---|
| Shell wall | 1.3 mm nominal, 1.28 mm at the thinnest brow corner |
| Body curves | parabolas through the measured points, tangent where they meet; at most 4 degrees per facet as a rule, 7 at the worst |
| Raised trim | 0.45 x 0.35 mm (0.4 nozzle), 0.25 x 0.22 mm (0.2 nozzle) |
| Chassis clearance | 0.25 mm per side |
| Wheelsets | 33" HO, 25.8 mm pinpoint axles |
| Screws | M2 x 6, pan heads up to 5 mm |

**Smooth curves.** The body used to run straight from one measured point to the next, which left facets 14 degrees apart along the whole roof shoulder, up to
19 at the bonnet corners and 32 at the brow corners. The same points are now joined by smooth curves, and the roof and side meet exactly at the brow,
where they were up to 4" apart. The outline, length, width and height are the same; the surface moved by 0.43 mm at the brow corners and by less than 0.1 mm at
the bonnet corners. The paper decals still fit: a side paper would be 0.012 mm longer at each end. The bends in the side at floor and belt height
are rounded over 6" each way (G).

Checked in software: all 11 detailed-model STLs are closed meshes and fit a 256 mm bed; assembled length and width match
the datasheet, height is 0.35 mm over because of the raised bonnet joint band; no collisions between
shell, chassis and trucks (trucks at 0 and +/-12 degrees), for A and B cars.
Not checked: printing, wheelset fit, coupler height.

`python3 tools/build.py --checks` runs all the collision checks, and some controls that must collide, such as `check_chassis` with `clr=-0.1`. For `check_swing`, a truck raised 1.2 mm at 12 degrees touches the skirt. Do not check by importing the STLs back into
OpenSCAD 2021.01: it rejects them, then reports "empty", which looks like a pass.

## Raised trim
**What was wrong:** ribs, drip rail, and bonnet mouldings had flat undersides, so the whole first line of each hung in the air beside the wall. On the first Amfleet two such ribs came off. The G-code of our plate showed the same:
each of the eight ribs began with strands up to 46 mm long, and the drip rail with one of 240 mm on each side.

**Now** each line grows out of the wall in three steps of one layer, 0.12 mm, and is 0.18 mm taller (`lines()`); window and door frames and the small boxes do the same (`grow()`). After the Amfleet's `ribs_2d()`.

| A car's plate, walls in midair for more than 12 mm | Before | Now |
|---|---|---|
| Ribs, mouldings, drip rail, lower edges of the window frames | 2199 mm | 0 |
| All | 3693 mm | 1494 mm |

What is left was there before: tops of the windows and their bars, the steps at the ends, and the edge of the lower end ceilings. Measured with `tools/check_gcode.py`. Not printed yet.

**The ceiling stays as it is.** The Amfleet went from a flat ceiling to a vault without supports, because fine grooves across its flat middle cut the first layer into patches that hung and turned to strings. This one has never had grooves there. A vault was
tried in the slicer, 30 degrees up to a crown 9 mm wide at 140" ATR, for the A car's plate:

| Ceiling | Supports | Time | Plastic |
|---|---|---|---|
| **flat, as measured** | **tree (auto), critical regions only, with the 6 mm line** | **7.2 h** | **99 g** |
| flat | tree (manual): the line, and everything under 3.8 mm | 7.8 | 103 |
| vault | tree (auto), critical regions only | 7.6 | 103 |
| vault | tree (manual): only under 3.8 mm | 7.1 | 98 |

So a vault would save next to nothing here, and would lose the measured section. It would spare taking out the line of supports: if that gives trouble in a print, it is the thing to try.

## Couplers
`couplers.scad` holds the Acela's couplers; what depends on the car is in its first block, so that the file can go to other models. What had to change on the car:
- **Seat:** 21 mm wide instead of 9.5, for the 13.2 mm wide hooks and their swing. It is 0.1 mm deep. The pads of the shell screws beside it stay whole.
- **End platform and apron:** their undersides were at 11.37 mm and the coupler's top is at 11.52, so they touched, as a bought coupler box would have. The middle 21 mm are now cut to 11.62 mm.
- **Screw:** the seat has only 1.9 mm of plastic, not the 3.2 mm of the Acela's pads. So 4.1 mm of coupler is left above the screw head instead of 2.8, and an M2 x 6 ends level with the floor. How well it holds is not tested.
- **Length:** screws 9 mm from the ends, 4 mm between the cars, 22 mm from screw to screw. That is the Acela's "8" coupler, so the halves also match in length.
- **Curves:** on a plain curve of 18" radius nothing touches; there the trucks have turned 12 degrees, as far as was checked. In an S-curve the ends move apart sideways and the coupler swings much further, 27 degrees at 34" and 52 at 18".
  At 32" the hook grazes the pad of a shell screw; at 18" it hits the end of a car, which the checks use as a control.

## The four projects side by side
For the next car. Where [Acela](https://github.com/jsoltren/acela-express), [Amfleet](https://github.com/jsoltren/amfleet), [M3 and M2](https://github.com/jsoltren/lirr_mnr_m3), and this one stand on January 1, 2027, read from their files and G-code.

| | What works best so far | R46 | M3, M2 | Amfleet, Metroliner | Acela |
|---|---|---|---|---|---|
| Couplers | printed bar and hook, 6 mm tall, solid, with a catch | yes | no | no | yes, the source |
| Ceiling | nothing drawn across the flat middle; or a vault without supports | flat, plain | flat, **with grooves** | vault | flat, **with grooves** |
| Raised lines | sloped underside, three steps | yes | **flat** | yes, the source | **flat** |
| Screws along the middle | two or more, in the open | two | four, at the doors | two | **none on the coaches** |
| Axle clips | mouth 0.32 mm under the axle | same | same | same, **printed, perfect** | same |
| `check_gcode.py` | with walls in midair | yes, the source | older | none | older |
| Walls in midair, first plate | less is better | 1494 mm | **5846** | 746 | 1342 |

**The grooves are the main warning.** The M3's "Lessons for the next car" recommends drawing the lights as lines across the flat middle. The Amfleet followed that, and its ceiling came out as strings. In the G-code of its first print 1745 mm hung in one layer of the main
ceiling. The M3's present plate has 3017 mm in the one and 1637 in the other of its two ceilings: expect the same. Leave the middle plain.

**For a new car, start with:**
1. Body and ceiling: 30 degree sides, and a plain middle. If the roof leaves room, a vault with a crown under 9 mm needs no supports; if not, a flat middle up to 25 mm with one 6 mm line of supports.
2. Every raised line with a sloped underside, 0.45 mm wide and three layers of steps.
3. Six shell screws, two of them near the middle, placed before the underfloor equipment.
4. Coupler pads 10.4 mm wide and 3 mm or more thick at 11.52 mm above the rail, with 13.2 mm free beside and around them, and nothing lower than 11.6 mm in front. Then `couplers.scad` fits as it is.
5. Trucks, axles, and wheels as on the Amfleet, which were perfect in print.
6. Clearances from the Acela's "For other projects," which says what was printed and what was not.
7. Slice, and run `tools/check_gcode.py`, before the first print.

**Still waiting for a print:** the vault, the sloped undersides, the couplers' present fit, and the clips of the M3 and R46.

## One plate per car
`plates/R46_A_B.3mf`, written by `plates/make_plate.py`. Checked by slicing with Bambu Studio 2.9.2 from the command line and measuring the G-code: no errors or warnings on either plate.
Not checked: opening it in the program's window, and any print. **Written so that the [M3 project](https://github.com/jsoltren/lirr_mnr_m3) can use it too.**

### What the X1C leaves free
| Limit | Value |
|---|---|
| Bed | 256 x 256 mm |
| Corner it cannot print, front left | 18 x 28. Bambu Studio refused to slice when the shell's outline reached into it |
| Start-up lines along the front | up to y = 12 at x = 18-240: the purge line, and more lines if flow calibration is on. The slicer does **not** warn about these. We keep the front 13 free |
| G-code against model positions | the G-code for this printer has y 2 mm lower than the part's place on the bed; allow for that when measuring it |

### Turning the parts
Three long parts side by side at 45 degrees leave the least room; a flatter angle is better, until the longest part no longer fits across the bed. For parts of about 253 mm at the outside and
the shell (261 x 35) between them, with 5.5 mm kept at the edges and the front 12.5 free:

| Angle | Gap between the parts, A car |
|---|---|
| 45 | 0.3 mm |
| 38 | 2.2 |
| 34 | 5.3 |
| 30 | 9.6 |
| 28 | 12.3 |

We use 27 degrees with 7 mm at the edges: 11.7 mm between parts, so that two 5 mm brims fit. The long axis runs from back left to front right, away from the corner that cannot be printed.
Small parts go in the free corner at the back right.

### Brims
- **An outer brim may run past the edge of the bed.** The slicer cuts it off 0.2 mm inside and slices without a warning (tested at the left edge, with a chassis 1.7 mm from it). So only the part itself has to fit,
  not the part and its brim, and a brim cut short at a corner or two is acceptable to us. It is not cut off at the start-up lines, which are up to us to avoid.
- Two parts closer than two brims share one: at 5 mm apart the gap was filled with a single layer, with no line printed twice. They then come off the bed joined, and are cut apart.
- "Outer and inner brim" for the shell. The inner one is left out where supports stand on the bed.
- "Auto" gave no brim on any of the big parts.

### A line of supports down the ceiling
A support enforcer (a part of type `support_enforcer` in the object) 6 mm wide, from just below the ceiling to just above it, with "Support critical regions only" left on. It gives trees about 8 mm wide
that end one layer below the ceiling.
- **Do not let the strip cross an edge of the ceiling.** Where it ran over the step between the main and the lower end ceiling, or the slot for the cab bulkhead, the slicer supported the lower ceiling at its full width,
  26 mm: 7.8 h per plate, not 7. So there is a separate strip for each part of the ceiling.
- **How far short of the edge matters.** 0.6 mm or less: full width again. 3.5 mm: lines beside the gaps bridge the full 22-26 mm, 57 of them on the A car. 1.0 and 1.2 mm: neither. We use 1.2.
- **Checked in the G-code,** both cars: in the first layer of each ceiling no line runs more than 9.9 mm with nothing under it, half of them less than 7 (main) or 9 mm (ends).
- Without "critical regions only" the trees spread under the whole ceiling: nearly 3 h and 20 g more for one shell.

### Settings inside a project file
- Settings that differ from Bambu's profile are listed in `different_settings_to_system`. We list them so that the program should show them as changes; that is not tested in its window.
- Plates lie 307.2 mm apart (1.2 x the bed) in the file.
- Garolite is set up as "High Temp Plate" at 65 C. The profile's own value for that plate is 55.

### For the M3
**A whole M3 fits on one plate: its owner has printed one that way,** with the 5 mm brims of the big parts cut off in places by the edge of the bed. That is fine, and is the way to do it for parts this long.
- So lay the parts out by their own outlines, right up to the edges, and let the slicer cut the brims.
- By the outlines, the shell (296 x 37), chassis (288 x 36) and both halves of the interior fit together at about 37 degrees, 0.5 mm from the edges:

| Kept free along the front | Gap between shell and chassis |
|---|---|
| 0 | 10.6 mm |
| 5 | 7.4 |
| 8 | 5.0 |
| 13, clear of all start-up lines | 1.0 |

- An earlier version of this section said that the M3 needs two plates. That was wrong: it added safety margins at the edges that are not needed.

## Open questions, most useful first
1. What the underfloor boxes are, and where the battery, static converter (A) and compressor (B) sit. A photo from below
   would settle most of it.
2. Height of the blind-end door opening: a straight-on photo would settle it.
3. Whether the destination sign position is the same on B cars (assumed from the datasheet drawing).
4. Cab: the operator's seat mounting.
5. The two poles nearest the No. 2 end, the poles in A cars, and the cab ceiling.

## Sources
1. https://en.wikipedia.org/wiki/R46_(New_York_City_Subway_car)
2. https://the-blueprints.com/vectordrawings/show/7293/r46_new_york_city_subway_car
3. https://www.nycsubway.org/wiki/R-46_(Pullman-Standard,_1974-1975)
4. https://www.nycsubway.org/img/cars/sheet-r46.jpg (NYCT datasheet)
5. https://www.kadee.com/520-ho-scale-33-diameter-smooth-back-metal-code-110-wheels-freight-and-passenger
6. https://www.intermountain-railway.com/wheels.htm
7. https://engrxiv.org/preprint/download/3421/6136/4902 (Berkovich, Levine, Reddy, Lu, "Observed Customer Standing
   Behaviours and Seat Preferences on Board Subway Cars in New York City", TRB 13-1693, slide 4)
8. https://forgotten-ny.com/2018/01/r-46-subway-cars/ (seen only as a search summary)

Photos are on Wikimedia Commons, https://commons.wikimedia.org/wiki/Category:R46_(New_York_City_Subway_car).
They are not copied here; check each file page for its license.
- [a] `R46 A Far Rockaway 1.JPG`
- [b] `February 1 Snow Storm (50899718402).jpg` (car 5684)
- [c] `MTA NYC Subway R46 cars 6153 & 6207.jpg`
- [d] `Rock Park S originating at Broad Channel.jpg` (car 6144)
- [e] `An A train in Broad Channel.JPG`
- [f] `F leaving Smith-9th.jpeg` (car 5710)
- [g] `R46 C Train LCD Exterior View.jpg`
- [h] `R46 W Train LCD Signage.jpg`
- [i] `NYC Subway R46 6207.jpg`
- [m] `Ditmars Boulevard from above 2 vc.jpg` (5606, 5607)
- [n] `R46 6164 interior.jpg`
- [o] `NYC subway R46 car interior August 2025.jpg`
- [p] `From the S (Rkwy) train td 01 - R46 No. 6127.jpg`
- [q] `DSC02992subway.jpg`
- [r] `Empty A Train.jpg` (car 5839)
- [t] `Interior of R46 New York Subway Train.jpg`
- [s] `R46 5884 Number Plate.jpg`

Videos (title, YouTube ID; local copies in `cab/`, not committed):
- [v1] "R46 #6192 with a kicked off cab door", KkWYWwv7zII
- [v2] "The inside of an R46 cab", eNQBTKrumT8
- [v3] "R46 A Train Railfan Window Cab Ride Towards Rockaway Park (8/4/18)", 8xrLNCLId8Q
- [v4] "THE INSIDE OF A R46 SUBWAY CAR", RfnFH2_iYyw (car 5981)

On nycsubway.org, linked from [3]:
- [j] image 119450 (car 681)
- [k] image 5802, platforms from above
- [l] image 5803, platforms and end door from the side
- also image 71165 (car 5496), front three-quarter
- [u] image 110384, No. 2 end of an A car in the shop (photo copyright 2010 John Dooley)
- [w] image 120268, No. 2 end of car 936 on a flat car, as delivered

Supplied by the owner of this model:
- [x] `DSC03002subway.jpg`, interior of car 5617 at the No. 2 end

nycsubway.org's robots.txt disallows `/perl/show` and `/perl/showpix` to automated tools. Only the wiki
page and image files it shows were fetched, with pauses. Browse the gallery by hand for more.
