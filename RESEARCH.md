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
  Storm door sits back in its opening; the datasheet gives no depth, 4" is an estimate (G).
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
- The plain shells pass the same chassis, insertion and joint checks as the detailed ones.

## Guesses and simplifications (G)
- Underfloor equipment is representative; truck sideframes are generic, not the Buckeye casting.
- Rib count and pitch are adjusted for printability (4 per group).
- Omitted: safety chains, hoses, wipers, tread-plate texture.

## Wheels
Real wheels measure about 34" on the datasheet drawing. Nearest common HO size is 33" (9.6 mm).
Axle lengths vary by maker: a retailer lists Kadee #520 [5] at 1.018", InterMountain [6] lists 1.006".
Neither has been tried in the printed truck.

## Model engineering choices
| Item | Value |
|---|---|
| Shell wall | 1.3 mm nominal, 1.05 mm at the thinnest brow corner |
| Raised trim | 0.45 x 0.35 mm (0.4 nozzle), 0.25 x 0.22 mm (0.2 nozzle) |
| Chassis clearance | 0.25 mm per side |
| Wheelsets | 33" HO, 25.8 mm pinpoint axles |
| Screws | M2 |

Checked in software: all 11 detailed-model STLs are closed meshes and fit a 256 mm bed; assembled length and width match
the datasheet, height is 0.35 mm over because of the raised bonnet joint band; no collisions between
shell, chassis and trucks (trucks at 0 and +/-12 degrees), for A and B cars.
Not checked: slicing, printing, wheelset fit, coupler height, minimum curve radius.

Rerun the collision checks with `part="check_chassis"`, `check_insert`, `check_joint`,
`check_lap` and `check_swing`: each should report an empty object. As a control,
`check_chassis` with `clr=-0.1` must not be empty. Do not check by importing the STLs back into
OpenSCAD 2021.01: it rejects them, then reports "empty", which looks like a pass.

## Open questions, most useful first
1. Truck sideframe and underfloor layout, from a square-on side photo.
2. Depth of the end door recess.
3. Whether the destination sign position is the same on B cars (assumed from the datasheet drawing).

## Sources
1. https://en.wikipedia.org/wiki/R46_(New_York_City_Subway_car)
2. https://the-blueprints.com/vectordrawings/show/7293/r46_new_york_city_subway_car
3. https://www.nycsubway.org/wiki/R-46_(Pullman-Standard,_1974-1975)
4. https://www.nycsubway.org/img/cars/sheet-r46.jpg (NYCT datasheet)
5. https://www.kadee.com/520-ho-scale-33-diameter-smooth-back-metal-code-110-wheels-freight-and-passenger
6. https://www.intermountain-railway.com/wheels.htm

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

On nycsubway.org, linked from [3]:
- [j] image 119450 (car 681)
- [k] image 5802, platforms from above
- [l] image 5803, platforms and end door from the side
- also image 71165 (car 5496), front three-quarter

nycsubway.org's robots.txt disallows `/perl/show` and `/perl/showpix` to automated tools. Only the wiki
page and image files it shows were fetched, with pauses. Browse the gallery by hand for more.
