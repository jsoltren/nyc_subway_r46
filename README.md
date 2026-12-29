# NYC Subway R46, HO scale (1:87.1)

`r46.scad` is the parametric source. Set `part`, `car` ("A" cab / "B" no cab) and `nozzle`
(0.4 or 0.2) in the Customizer, or:

    openscad -o out.stl -D 'part="shell"' -D 'car="A"' -D 'nozzle=0.2' r46.scad

The files in `stl/` are for the 0.4 mm nozzle, except the interiors, which need the 0.2. A shell takes about 30 s to export.

## Parts for one car
| Part | Qty | Size (mm) |
|---|---|---|
| `shell` | 1 | 261 long, turned 45 degrees: 200 x 200 on the bed |
| or `shell_front` + `shell_rear` | 1 each | 124 and 142 long, glued at an internal collar |
| `chassis` (or `chassis_front` + `chassis_rear`) | 1 | 257 long, also turned 45 degrees |
| `truck` | 2 | 36 x 34; long horn toward the middle of the car |
| `interior` (or `interior_front` + `interior_rear`), optional | 1 | 253 long, also turned 45 degrees |
| `wheels` (optional, display only) | 2 | 4 wheels and 2 sleeves each |

Also needed: M2 screws (2 truck, 4 shell-to-chassis, 2 couplers, 2 optional at the chassis
lap), body-mount knuckle couplers, and clear sheet for glazing.

## Assembled cars, for sharing
`stl/A_assembled.stl` and `stl/B_assembled.stl` (`part="display"`) are whole cars fused into one solid each: detailed
shell, chassis, interior, trucks and wheels. They are for viewing, not for printing a running model: nothing
comes apart, the wheels do not turn, and the supports inside cannot be removed (see "Supports").

## Quicker shells, with few or no supports
The detailed shell needs tree supports only because of its roof. These versions have the same outside, sizes and joints between
cars, and can be mixed with the others in a train. Times are Bambu Studio's estimates for one car.

| Part | What it is | Chassis and interior | Supports | 0.4 nozzle | 0.2 nozzle |
|---|---|---|---|---|---|
| `shell` | as before, open windows | both | trees, full height | 5.6 h, 59 g | 12 h, 53 g |
| `shell_ceiling` | open windows, with the car's ceiling built in under the roof | both | 3 minutes' worth, at the ends | 2.5 h, 41 g | 7.2 h, 41 g |
| `shell_filled` | detailed, windows filled in; hollow | chassis only | 3 minutes' worth, at the ends | 3.0 h, 55 g | 8.4 h, 52 g |
| `shell_flat` | detailed, windows filled in, solid with a flat bottom | none | **none** | 2.2 h, 60 g | 7.1 h, 51 g |
| `paper_shell_flat` | paper-sided, solid with a flat bottom | none | **none** | 1.5 h, 59 g | 6.6 h, 51 g |

All have `_front` and `_rear` halves too.
- **`shell_ceiling`** has the real car's sloped advertisement panels and lower end ceilings. The slopes hold up the middle, which is
  then a 23 mm bridge (27 mm at the ends), so the middle is plain. Turn on tree supports with "Support critical regions only" and "On build plate only":
  only the screw blocks and end platforms get any, 1.5-3.5 mm tall.
- **`shell_filled`**: the same support settings. The panes are set back 0.4-0.8 mm, to paint or cover with film.
- **The flat ones** print with supports off, 2 walls and 8% infill (the figures above; 3 walls and 15% come to 2.8 h and 87 g). They have no
  underfloor equipment. To run one, use two printed `spacers` and two M2 x 10 screws: spacer on the truck, screw up through both into
  the body. Shallow pockets clear the wheels to 12 degrees of swing, and slots at the ends take the coupler boxes. For a bottom
  with nothing in it, set `flat_run=false`. Glue the halves over two pins of 1.75 mm filament, 15 mm long.

### Separate ceiling
`ceiling` (or `ceiling_front` + `ceiling_rear`) goes under the roof of the existing detailed `shell`, and shows more than the built-in
one: light strip in six lengths, air diffuser slots, advertisement panels, and holes over the tray's for the stanchions. It prints
upside down as it lies, with no supports: 8 g, 25 min with the 0.4 nozzle, 1.2 h with the 0.2. Push it up from below until it meets the
curve of the roof and glue it along the edges, then fit the interior. The A car's comes in two pieces; the cab bulkhead goes
up between them. The halves leave a 10 mm gap at the shell's joint, for the collar; one stanchion ends in that gap. The shell itself still needs its tree supports.

## Paper-sided version
`paper_shell` (or `paper_shell_front` + `paper_shell_rear`) replaces the detailed shell: the same
outline and mounts, but with smooth, closed sides and cab front for printed paper, which is glued on.
The roof and blind ends stay bare plastic, so they keep the air conditioning grilles and the recessed
end doors: one on the A car, two on the B car. Those doors are closed and smooth, for the end door
decals: the recess is 9.3 x 23.9 mm, and the paper is 0.15 mm smaller all round. The doors need no supports: the top of the recess is a 9.3 mm bridge,
1.2 mm deep. The ceiling and end platforms still do, as on the detailed shell (see "Supports").

`paper/R46_decals_6194.pdf` is a complete A-B-B-A set, **6194-6195-6197-6196**, on two US Letter
landscape sheets. Print at 100% and check the ruler on the sheet. Cut on the magenta lines, cut the
slots for the thresholds, glue the sides first, then the front and the end doors. For another set:

    python3 paper/decals.py 5482      # needs pycairo; writes paper/R46_decals_5482.pdf

The route (R, Broadway Local) comes from the 2019-2021 sheets: `lcd_R_broadway_local.png` for the
sides, and the letter in `front()` for the cab. One set needs 2 A shells and 2 B shells.
The rear halves of A and B are the same part.

## Interior
`interior` is a tray with all the seats, windscreens, the cab bulkhead with its door, the
operator's seat and the hand brake. The cab is open across the full width of the car, and follows videos of the real one. The A car has 70 seats and the B car 76, as on the real cars. It fits the detailed
shell and the existing chassis; neither had to change. (It fits the paper-sided shell too, but cannot be seen there.)

### The loose corner pieces
Each interior comes with four small separate pieces, two at each end of the car (the `_front` and `_rear` files have two
each). They sit on top of the screw blocks in the corners of the shell. The blocks would hit them on the way down if they were
part of the tray. **Left and right are always as seen facing forward**, toward the No. 1 (cab) end.

| Piece | Files | Goes at |
|---|---|---|
| Operator's console, with the controller handle and gauges | `A_interior`, `A_interior_front` | No. 1 end, right |
| Tall thin panel with the brake lever: the cab's front wall beside the storm door, closing off the route sign | `A_interior`, `A_interior_front` | No. 1 end, left |
| Two pairs of seats, mirror images | `B_interior`, `B_interior_front` | No. 1 end, one each side |
| Pair of seats with an end panel | all full and `_rear` interiors | No. 2 end, right |
| Tall solid block: the equipment locker | all full and `_rear` interiors | No. 2 end, left |

The console, tall panel and locker each stand above a matching foot on the tray. All four pieces are for looks only and can
be left out.

### Fitting it
1. Glue the corner pieces on top of the screw blocks inside the shell, straight sides against the car side.
2. Set the tray on the chassis (glue or double-sided tape) and lower the shell over it.

Print with the 0.2 mm nozzle, 0.10 mm layers, flat on the floor side, no supports. Use shell-to-chassis
screws no longer than M2 x 4 and truck screws no longer than M2 x 8, so they do not reach the seats or lift the
tray. The eight small holes along the aisle take 0.5 mm wire for the stanchions. As in the real car, the six middle ones alternate
left and right of the center line.

## Wheels
**To run it:** buy 4 metal HO 33" wheelsets per car, with RP-25 code 110 wheels and pinpoint
axles about 1.015" (25.8 mm) long. Kadee #520 is one candidate (a retailer lists its axle at
1.018"). InterMountain lists 1.006", which will be looser. Spread the sideframes gently and snap
the axles into the cups. If your axles differ, set `axle_len` to the measured length.
33" is 0.3 mm smaller than the real car's roughly 34" wheels.

**For a shelf model:** print `wheels`. The axles are 1.75 mm filament: cut 4 pieces 25.6 mm long
and sharpen both ends to a point. Slide on wheel, sleeve, wheel, flanges inward against the
sleeve, which sets the gauge. FDM flanges are too rough to run well.

## Printing (Bambu X1C)
- The one-piece shell fits the 256 mm bed diagonally, so there is no joint to hide. Do not let
  auto-arrange turn it.
- 0.4 mm nozzle: 0.12 mm layers, 3 walls, Arachne wall generator. Trim is 0.45 mm wide, 0.35 high.
- 0.2 mm nozzle: re-export with `nozzle=0.2` for finer trim (0.25 wide, 0.22 high), 0.08-0.10 layers.
- ABS shrinks more and may warp on the long diagonal: add a brim, or print the halves.
  Print shell and chassis in the same material so they shrink together.
- Print one truck first, then `shell_front`, before committing to a full shell.

### Supports
From slicing the files in Bambu Studio 2.9.2 with its own X1C profiles: "0.12mm Fine" for the 0.4 mm nozzle and
"0.10mm Standard" for the 0.2, in Bambu PLA Basic. **None of this has been test-printed.** Print every part the way its STL lies,
except the truck.

| Part (A and B alike) | 0.4 mm nozzle | 0.2 mm nozzle |
|---|---|---|
| `shell`, `shell_front`, `shell_rear` | Tree (auto), on build plate only | The same, plus support blockers on the sides and blind ends |
| `paper_shell`, `paper_shell_front`, `paper_shell_rear` | Tree (auto), on build plate only | The same; no blockers needed |
| `chassis`, `chassis_front` | None | None |
| `chassis_rear` | Tree (auto): the lap joint only | Tree (auto), with "Support critical regions only" |
| `truck`, **turned upside down** | Tree (auto), on build plate only | The same, with "Support critical regions only" |
| `interior`, `interior_front`, `interior_rear` | Not recommended: the details are too thin | None |
| `wheels` | None; add a brim for the two thin sleeves | None; add a brim |
| `shell_ceiling`, `shell_filled` and their halves | Tree (auto), on build plate only, "Support critical regions only" | The same |
| `shell_flat`, `paper_shell_flat` and their halves, `ceiling`, `spacers` | None | None |
| `A_assembled`, `B_assembled` | Tree (auto), build plate only **off** | The same |

Leave the other support settings at the profile's defaults. Tree is the choice for the shells even though Normal is
quicker with the 0.4 (2.0 h against 2.9 h for `A_shell_rear`): Normal uses 47 g instead of 33 g, and with the 0.2 it props more of
the doors and windows.

**Shells.** The supports hold up the whole ceiling, the end platforms, the chassis ledges and the screw blocks. They
make up about 40% of the plastic with the 0.4 nozzle and 30% with the 0.2, and about half of the printing time.
- Do not use "Support critical regions only" on these: it leaves the ceiling unsupported. To avoid the trees, print `shell_ceiling` instead.
- Other orientations do not help enough. For `A_shell_rear` with the 0.4 (2.9 h upright): on end 2.3-2.4 h, with supports on the end wall or platform;
  upside down 1.6 h, but the roof is then the side with the support marks.
- With the 0.4, no supports touch the outside of the car above the end platforms.
- With the 0.2, the detailed shell also gets trees up the outside, to some window and door tops and to the blind-end
  door. To keep them off, add a support blocker (a cube, scaled) along each side: from 5 to 26 mm above the bed, and from
  outside the car to 2.5 mm inside its outer face. Add one at each blind end: 16 mm wide, from 5 to 29 mm above the bed, reaching
  5 mm into the car. For the one-piece shell, turn them 45 degrees too. The window tops are then 17 mm bridges, as with the 0.4.
- Pull the trees out through the open bottom. The ceiling can stay rough, but scrape the undersides of the ledges and screw
  blocks flat: the chassis seats against them.

**Chassis.** Only `chassis_rear` needs support: the lap tongue, 12 mm long, hangs 1 mm above the bed. Scrape its face flat
before gluing. The one-piece chassis has no lap, so it needs nothing.

**Truck.** Turn it upside down in the slicer (rotate 180 degrees about X). It then stands on the flat tops of the sideframes, about
150 mm2 on the bed. Upright it would stand on only 27 mm2 of shoes and brackets, with supports under almost everything.
- With the 0.4, the supports touch only the top of the bolster and the motors, not the visible sideframes. With the 0.2 they also hold up
  the third-rail shoe beams and springs.
- Sand the top of the bolster flat afterwards: the chassis turns on it.

**Assembled cars.** Turn them 45 degrees to fit the bed. Many supports stand on the seats and floor and stay inside for good, in view
through the windows. With "on build plate only", some overhangs get no support at all.

**ABS.** `A_shell_rear` and `chassis_rear` were also sliced in Bambu ABS with the 0.4: the supports are the same. The profile does not
accept the Cool Plate; use the Textured PEI plate.

| With these supports | 0.4 mm nozzle | 0.2 mm nozzle |
|---|---|---|
| `shell` | 59-60 g, 5.6 h | 53 g, 12 h |
| `shell_front` / `shell_rear` | 29 g, 2.8 h / 33 g, 3.0 h | 25-26 g, 5.7-6 h / 28 g, 6.3 h |
| `paper_shell` | 61-62 g, 4.6-4.8 h | 54 g, 11 h |
| `chassis` | 22 g, 1 h | 20 g, 3 h |
| `truck`, each | 2.7 g, 15 min | 2.6 g, 35 min |
| `interior` | - | 17 g, 3-3.3 h |
| `A_assembled`, `B_assembled` | 114-115 g, 10 h | 102-103 g, 23 h |

These are Bambu Studio's estimates. Shells for the 0.4 have 3 walls and Arachne, as above; the rest use the profile's own walls.

## Accuracy
Main dimensions are from an NYCT datasheet; other detail is measured from photos. See RESEARCH.md.
- `docs/chassis_labels.pdf` names every part of the chassis and truck, with the evidence for each. Its script
  `docs/chassis_labels.py` redraws it from the STLs.
- Underfloor equipment is placed from side photos, to about 10 in on the real car. The grids and air tank are certain;
  what most of the boxes are is not. A and B cars share one chassis, although the real ones differ somewhere.
- Guessed: how far the underfloor boxes reach inward, traction motors, depth of the end door recess.
- Left smooth for decals: route sign, destination signs, car numbers, MTA roundel.
- Left out: safety chains, spring hoses, wipers, tread-plate texture. Brackets are there.
