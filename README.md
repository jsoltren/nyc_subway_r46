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
comes apart, the wheels do not turn, and the interior would need supports that cannot be removed.

## Paper-sided version
`paper_shell` (or `paper_shell_front` + `paper_shell_rear`) replaces the detailed shell: the same
outline and mounts, but with smooth, closed sides and cab front for printed paper, which is glued on.
The roof and blind ends stay bare plastic, so they keep the air conditioning grilles and the recessed
end doors: one on the A car, two on the B car. Those doors are closed and smooth, for the end door
decals: the recess is 9.3 x 23.9 mm, and the paper is 0.15 mm smaller all round. The doors need no supports: the top of the recess is a 9.3 mm bridge,
1.2 mm deep. The ceiling and end platforms still do, as on the detailed shell.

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
tray. The eight small holes along the aisle take 0.5 mm wire for the stanchions.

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
- Shell: print upright on its skirt with tree supports. The ceiling, the end platforms and the
  storm door openings need them; the side window tops are 17 mm bridges.
- 0.4 mm nozzle: 0.12 mm layers, 3 walls, Arachne wall generator. Trim is 0.45 mm wide, 0.35 high.
- 0.2 mm nozzle: re-export with `nozzle=0.2` for finer trim (0.25 wide, 0.22 high), 0.08-0.10 layers.
- Chassis prints flat, floor side down, no supports. Trucks print upright and need
  supports under the bolster, sideframes and horns.
- ABS shrinks more and may warp on the long diagonal: add a brim, or print the halves.
  Print shell and chassis in the same material so they shrink together.
- Print one truck first, then `shell_front`, before committing to a full shell.

## Accuracy
Main dimensions are from an NYCT datasheet; other detail is measured from photos. See RESEARCH.md.
- `docs/chassis_labels.pdf` names every part of the chassis and truck, with the evidence for each. Its script
  `docs/chassis_labels.py` redraws it from the STLs.
- Underfloor equipment is placed from side photos, to about 10 in on the real car. The grids and air tank are certain;
  what most of the boxes are is not. A and B cars share one chassis, although the real ones differ somewhere.
- Guessed: how far the underfloor boxes reach inward, traction motors, depth of the end door recess.
- Left smooth for decals: route sign, destination signs, car numbers, MTA roundel.
- Left out: safety chains, spring hoses, wipers, tread-plate texture. Brackets are there.
