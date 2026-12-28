# R46 research notes

Findings behind `r46.scad`, gathered 2026-12-28. Heights are above top of rail (ATR).
HO conversion: mm = inches x 25.4 / 87.1.

Confidence: **P** published, **M** measured from photos (approximate), **U** unverified,
recalled without a source, **G** guess or simplification.

## Published figures
From the Wikipedia R46 infobox [1]; not cross-checked against an MTA or Pullman document.

| Item | Prototype | HO (mm) |
|---|---|---|
| Length over anticlimbers | 74' 8.5" (896.5") | 261.44 |
| Width over door thresholds | 10' (120") | 34.99 |
| Height | 12.08' (145") | 42.28 |
| Platform height (used as floor height) | 3.76' (45") | 13.2 |
| Side doors | 8 sets per car (4 per side), 50" wide | 14.6 |

Background, also from [1]:
- Built by Pullman-Standard 1975-78; 754 cars. Rebuilt by Morrison-Knudsen 1990-92.
- Stainless steel body with fiberglass end bonnets.
- A cars have cabs and even numbers; B cars have no cabs and odd numbers.
- Now numbered 5482-6207, plus 6208-6258 (even only). Originally 500-1278.
- Formations: 4-car sets (5482-6207) and married pairs (6208-6258).
- The infobox leaves floor height, wheels and trucks blank or absent.

## Unverified (U)
| Item | Value used | Variable |
|---|---|---|
| Truck centers | 54' (648") | `truck_c` |
| Truck wheelbase | 6' 10" (82") | `wheelb` |

The searches found no source for either. The prototype wheel diameter is not confirmed
either (34" recalled); the model uses standard 33" HO wheels.

## Measured from photos (M)
### Front end, mainly photo [a]
Scale about 3.86 px/in, taking the body as about 118" wide.
- Skirt bottom 36" ATR; raised about 5" across the middle, over the coupler.
- Sides near vertical up to a belt at about 78", then lean in: about 118" wide at the belt,
  105" at the top of the face.
- Storm door about 32" wide, 46-130" ATR, with a 24" x 41" window.
- Face windows about 86-126" ATR, inner edge 23.5" off center, outer edge sloping with the body.
- Seen from the front, the operator is on the left and the route sign on the right.
- Two lamps per side, 31" and 43.5" off center, 66" ATR.
- Anticlimber about 49" wide with three ribs.
- Roof bonnet curves back about 40" from the face.

### Sides, photos [b] [c] [d] [e]
- A car order from the front: cab window, door, window, door, window, door, window, door, blank panel.
- Side windows about 54" x 33", 85-118" ATR. Some have a hopper bar near the top.
- Cab side window about 22" x 40". Doors are recessed, with a tall narrow window in each leaf.
- Ribs in two groups, below the windows and above the sill, broken by the doors.
- Drip rail at the eave; louvred roof hatch just behind each bonnet.
- Number plate right of the first door; MTA roundel between cab window and first door.

### Door spacing (least certain measurement)
- A perspective fit to the four doors in photo [d] is consistent with equal spacing.
- Estimates of that spacing ranged from about 186" to 223", depending on the method.
- Photo [c] puts the last door's edge about 85" from the blind end, so its center is about 110" in.
- The first door center is about 133" from the cab end.
- Fitting those to the 896.5" length gives (896.5 - 133 - 110) / 3 = **218"**, the value used.

## Guesses and simplifications (G)
- B car: same 218" spacing, centered on the car. Not checked.
- Non-cab ends: cab-end shape without windows or lamps.
- Underfloor equipment is representative; truck sideframes are generic.
- Rib count and pitch are adjusted for printability.
- Omitted: safety chains, hoses, wipers.

## Model engineering choices
| Item | Value |
|---|---|
| Shell wall | 1.2 mm |
| Raised trim | 0.28 mm high, 0.40 mm wide |
| Chassis clearance | 0.25 mm per side |
| Wheelsets | 33" HO, 25.8 mm pinpoint axles; 26.04 mm between cup tips |
| Screws | M2 |

Checked in software: all 10 STLs watertight and single-bodied; assembled size matches the
published length, width and height; no collisions between shell, chassis and trucks, with the
trucks tested at 0 and +/-12 degrees; both joints and chassis insertion (tested 3 mm out) clear.
Not checked: slicing, printing, real wheelset fit, coupler height, minimum curve radius.

Rerun the collision checks with `part="check_chassis"`, `check_insert`, `check_joint`,
`check_lap` and `check_swing`. Each should report an empty object.

## Open questions, most useful first
1. Truck centers and wheelbase, from a drawing or manual.
2. Door and window positions for A and B cars, from a square-on side photo or drawing.
3. Appearance of the non-cab ends.
4. Underfloor equipment layout and truck sideframe detail.

Leads: the-blueprints.com sells an R46 vector drawing [2] (paid, not examined).
The nycsubway.org R46 page [3] gave no dimensions in a quick keyword search.
A brief search found no existing HO R44/R46 model.

## Sources
1. https://en.wikipedia.org/wiki/R46_(New_York_City_Subway_car)
2. https://the-blueprints.com/vectordrawings/show/7293/r46_new_york_city_subway_car
3. https://www.nycsubway.org/wiki/R-46_(Pullman-Standard,_1974-1975)

Photos are on Wikimedia Commons, https://commons.wikimedia.org/wiki/Category:R46_(New_York_City_Subway_car).
They are not copied here; check each file page for its license.
- [a] `R46 A Far Rockaway 1.JPG`
- [b] `February 1 Snow Storm (50899718402).jpg` (car 5684)
- [c] `MTA NYC Subway R46 cars 6153 & 6207.jpg`
- [d] `Rock Park S originating at Broad Channel.jpg` (car 6144)
- [e] `An A train in Broad Channel.JPG`
