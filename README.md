# NYC Subway R46, HO scale (1:87.1)

`r46.scad` is the parametric source. Set `part`, `car` ("A" cab / "B" no cab), `route`
and `car_number` in the Customizer, or:

    openscad -o out.stl -D 'part="shell_front"' -D 'car="A"' -D 'route="F"' -D 'car_number="5732"' r46.scad

## Parts for one car
| Part | Qty | Size (mm) |
|---|---|---|
| `shell` | 1 | 261 x 35 x 32 |
| or `shell_front` + `shell_rear` | 1 each | 122 and 145 long |
| `chassis` (or `chassis_front` + `chassis_rear`) | 1 | 257 long |
| `truck` | 2 | 31 x 33 |

Also needed: 4 metal 33" HO wheelsets with 25.8 mm (1.015") pinpoint axles, M2 screws
(2 truck, 4 shell-to-chassis, 2 couplers, 2 optional at the chassis lap), body-mount
knuckle couplers, and clear sheet for glazing.

## Printing
- Resin suits the shell best: trim is 0.28 mm high and 0.4 mm wide. On FDM use a 0.2-0.25 mm
  nozzle; with 0.4 mm, try `relief=0.4` and `line=0.5`.
- Shell and truck need supports. The chassis prints flat, floor side down.
- Print one truck first and check that the wheelsets spin freely. Adjust `axle_len` if not.
- Avoid brittle resin for trucks: the sideframes must flex for the axles to go in.

## Accuracy
- Published: length, height, width over sills, side door width, platform (floor) height.
- Unverified: 54 ft truck centres, 6'10" wheelbase.
- Scaled from photos: door spacing, windows, front layout, body taper, roof, ribs.
- Guesswork or simplified: underfloor equipment, truck detail, B car door positions, non-cab ends.
- Left out: safety chains, hoses and wipers. Brackets are there, so add them in wire.
