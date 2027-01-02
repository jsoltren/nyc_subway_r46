# NYC Subway R46, HO scale (1:87.1)

![An A car and a B car of an R train, with the decals](docs/train.jpg)

A 3D-printable model of the New York City Subway's R46 cars, as rebuilt in 1990-92: detailed shells, a full interior, chassis, trucks and decals
for a four-car R train. Made for a Bambu X1C with PLA; everything is parametric OpenSCAD. The pictures here are renderings of the STLs, not
photos of printed cars; the track is only for show.


`r46.scad` is the parametric source. Set `part` and `car` ("A" cab / "B" no cab) in the Customizer, or:

    openscad -o out.stl -D 'part="shell"' -D 'car="A"' r46.scad

Everything in `stl/` is for the 0.4 mm nozzle, interiors and seats included. A detailed shell takes about 2.5 minutes to export,
the paper ones less than one. The couplers are in `couplers.scad`, which `r46.scad` reads. `python3 tools/build.py` exports every part in parallel and runs all the checks;
`tools/build.py A_shell chassis` only those parts. `facet_deg` sets how smooth the body's curves are: the degrees from one facet to the next, normally 4. For a quicker,
coarser draft add `-D facet_deg=12`.

## Family photo
![The R46 with the LIRR's M3 of about 2001 on the next track](docs/family.jpg)

The R46 and a relative from the Long Island Rail Road: the [LIRR and Metro-North M3](https://github.com/jsoltren/lirr_mnr_m3), an HO model made the same way,
here in its LIRR look of about 2001. The clip-in wheels below come from that project. It is not needed to build this one.

## Parts for one car
![Exploded view: shell, interior, chassis and trucks](docs/exploded.jpg)

| Part | Qty | Size (mm) |
|---|---|---|
| `shell` | 1 | 261 long, turned 45 degrees: 200 x 200 on the bed |
| or `shell_front` + `shell_rear` | 1 each | 124 and 142 long, glued at an internal collar |
| `chassis` (or `chassis_front` + `chassis_rear`) | 1 | 257 long, also turned 45 degrees |
| `truck_clip` | 2 | 36 x 34; long horn toward the middle of the car. For printed wheels that clip in |
| or `truck` | 2 | the same outside. For bought metal wheelsets, or wheels on wire |
| `wheels_hollow` or `wheels_solid`, for `truck_clip` | 2 | 4 wheels and 2 axles each, to screw together or to glue (see "Wheels") |
| `interior` (or `interior_front` + `interior_rear`), optional | 1 | 253 long, also turned 45 degrees |
| `seats`, optional, goes with the interior | 1 | four small loose pieces (see "The loose corner pieces") |
| `wheels`, for `truck`, display only | 2 | 4 wheels and 2 spacer tubes each; the axles are 0.041" wire (see "Wheels") |
| `coupler_hook` or `coupler_bar` | 1 per car | two halves of a detachable coupler, one for each end; or one bar between two cars (see "Couplers") |

Also needed: M2 x 6 screws (see "Screws") and clear sheet for glazing. Body-mount knuckle couplers can take the place of the printed ones.

## Screws
Ten **M2 x 6 pan head screws** per car, with heads up to 5 mm wide, and eight more of the same if you screw the wheels together (`wheels_hollow`):
18 screws, one size for everything. Those of the car all go up from below. The lengths are worked
out from the model, not tested on a printed car.

| Where | Qty | Size | Fit |
|---|---|---|---|
| Chassis to shell, one in each corner | 4 | M2 x 6 | the head sits on a raised pad under the chassis; the screw ends 0.2 mm short of the corner seats |
| Chassis to shell, behind two of the middle doors | 2 | M2 x 6 | the same; both are in the open, clear of the equipment under the floor (see below) |
| Trucks, one in each | 2 | M2 x 6 | the head goes up into a 5.6 mm pocket under the truck; 4.5 mm of thread in the chassis |
| Wheels, `wheels_hollow` only, one in each wheel | 8 | M2 x 6 | the head sits 0.7 mm below the face of the wheel; about 4 mm of thread in the axle |
| Couplers, one at each end | 2 | M2 x 6 | printed ones: the head sinks into the coupler, and the screw ends level with the floor. For a bought coupler box: about 3.3 mm thick, measure yours. There is only 1.9 mm of plastic to grip |
| Chassis halves, if printed in two | 0 | glue instead | only 1 mm of thread, and anything over 2 mm long lifts the interior |

Longer screws reach the seats at the corners; at the trucks, anything over x8 lifts the interior.

**The two at the doors** keep the car from twisting: at the ends alone, shell and chassis were very flexible until the glue set. Each goes up into a block on
the floor inside the doorway, 12 mm wide and 3.5 mm tall, well below the door windows. The blocks also give about 2 cm2 more to glue, with or without the screws.
Going from the cab end, one is at the second door on the left, well inboard of the long air tank, and the other at the third door on the right.

**Mixing older prints:** shells, chassis and interiors printed before December 30, 2026 have no mounts at the doors, and files from December 30 and 31 had four.
- Any chassis fits any shell: use the screws that line up.
- An interior from before December 30 does not fit a newer shell, because the blocks need its cutouts. One with four cutouts does fit this shell, with two bare gaps in the floor.
- An interior with two cutouts does not fit a shell with four blocks.

**Different for the flat shells** (`shell_flat`, `paper_shell_flat`):
- **With the chassis:** the same, but the coupler screws should be M2 x 5, or x6 with 1 mm of washers. Without them an x6 could hit the
  solid body above and push the chassis down.
- **Without the chassis:** only two M2 x 12, through the trucks and the printed `spacers`. The couplers need the chassis.

Self-tapping screws for plastic grip best, but ordinary M2 machine screws should also cut their own thread. No nuts or inserts.
- The holes for the threads are 1.7 mm, the clearance holes 2.4. Stop as soon as a screw is snug: PLA strips easily.
- Leave the truck screws slightly loose, so that the trucks can swivel.
- A 2-56, the usual Kadee coupler screw, is slightly larger than M2: open the chassis hole to about 1.8 mm for it.

## Couplers
Printed couplers from [the Acela model](https://github.com/jsoltren/acela-express), fitted to this car. They screw to the seats under the ends of the chassis and turn on their screws, so leave those a little loose.

| | For | How |
|---|---|---|
| `coupler_bar` | cars that stay together | one bar between two cars, a screw at each end |
| `coupler_hook` | places where you want to take the train apart | half a bar on each car. Lift one car to separate them, lower it until it clicks to couple |

- Both halves of a `coupler_hook` are the same, so any car goes with any other, either way around. The file has two, enough for one car.
- **Curves:** the cars stand 4 mm apart, which clears an 18" radius. Where two curves meet in an S with no straight track between them, 34". From the software check, just not touching: allow a little more.
- **Put the sunk side down,** with the number and the wide holes for the screw heads facing the track.
- **Print them solid,** 100% infill with the rectilinear pattern. The build plates have that set.
- **Find your fit first.** The joint is the Acela's, and its latest fit has not been printed yet. That project's `plates/Fit_test.3mf` has three pairs with different springs, in under an hour. Put the best one into `leaf_t` in `couplers.scad`; if the tabs
  are tight even without the click, raise `coup_fit` there by 0.03. Then export the part again.
- **Not for the flat shells,** whose solid ends leave no room for these to swing. Use a coupler box there.
- **Shells and chassis from before January 1, 2027** have a seat that is too narrow and end platforms 0.15 mm too low. The bar fits with a 0.4 mm washer on top of each end; a hook would rub on the chassis.

## Assembled cars, for sharing
`stl/A_assembled.stl` and `stl/B_assembled.stl` (`part="display"`) are whole cars fused into one solid each: detailed
shell with its ceiling, chassis, interior, trucks and wheels. They are for viewing, not for printing a running model: nothing
comes apart, the wheels do not turn, and the supports inside cannot be removed (see "Supports").

## Choosing a shell
All have the same outline and couple together, so they can be mixed in a train. Times are Bambu Studio's estimates for one car with the 0.4 mm nozzle.

| Part | What it is | Chassis and interior | Supports | Time and plastic |
|---|---|---|---|---|
| `shell` | detailed, open windows, with the car's ceiling | both | 10 minutes' worth, at the ends and doorways | 2.5 h, 44 g |
| `shell_filled` | detailed, windows filled in; hollow | chassis only | 10 minutes' worth, at the ends and doorways | 2.9 h, 57 g |
| `shell_flat` | detailed, windows filled in, solid down to a recessed bottom | chassis only, optional | in the recess only, or none | 2.2 h, 57 g |
| `paper_shell` | paper-sided, hollow | both, but nothing shows | trees, full height | 5.2 h, 66 g |
| `paper_shell_flat` | paper-sided, solid down to a recessed bottom | chassis only, optional | in the recess only, or none | 1.5 h, 55 g |

All have `_front` and `_rear` halves too.
- **`shell`** has the real car's sloped advertisement panels and lower end ceilings, solid up to the roof. The slopes hold up the middle,
  which is then a 23 mm bridge (27 mm at the ends), so the middle is plain: no light strip or air diffusers. Turn on tree supports with "Support critical regions only" and "On build plate only":
  only the screw blocks, end platforms and end door floors get any, 1.5-3.5 mm tall.
- **`shell_filled`**: the same support settings. The panes are set back 0.4-0.8 mm, to paint or cover with film.
- **The flat ones** print with 2 walls and 8% infill. The figures above are without supports. They stand on the bottom of the skirt and end
  platforms. Inside that, the bottom is recessed 3.6 mm, up to floor level, in the shape and with the four screw holes of the hollow
  shells, so the existing `chassis` fits now or later, with its trucks and couplers.
  - The top of the recess is a 27 mm bridge, hidden by the chassis. Supports under it are cheap and easy to reach: see "Supports" for the
    settings. Without them, if it sags by more than 0.1 mm, scrape it until the chassis seats.
    The five shallow grooves in it make Bambu Studio lay the bridge across the car; without them it ran some of them 250 mm lengthwise.
    With another slicer, look at that layer in the preview.
  - Without a chassis it can stand on its trucks: use two printed `spacers` and two M2 x 12 screws, spacer on the truck, screw up through both
    into the body. The couplers need the chassis.
  - Glue the halves over two pins of 1.75 mm filament, 15 mm long.

## Decals for the detailed shells
![Cab front with the route sign decal in its recess](docs/front.jpg)

![The decal sheet](docs/decals.png)

`paper/R46_waterslide_6194.pdf` is one US Letter sheet of waterslide decals for a four-car R train, **6194-6195-6197-6196**, with
spares of everything. It fills the top half of the page, so the rest of the film can be used again. For another set:

    python3 paper/decal_sheet.py 5482      # needs pycairo; writes paper/R46_waterslide_5482.pdf

Print it on **white** film: the car numbers and logos need the white, and the yellow would be dull on clear film. Use the printer's finest setting
(the dots of the side signs are 0.1 mm) and no scaling; print on plain paper first, check the ruler, and try the cut pieces on the shell. Seal
inkjet prints with clear varnish before wetting them. A coat of gloss varnish on the plastic helps the decals to lie down over the layer lines.
Black pieces have no cut line: cut along the edge of the black, and touch up white edges with a black marker.

| Decal | Per car | Where |
|---|---|---|
| Front route sign, black with the R | 1, A cars only | In the recess at the right of the cab front, slanted edge outward. Three sizes, 0.1, 0.2 and 0.35 mm smaller all round than the recess: try the medium one first |
| Side sign | 2 | On the solid box in the top of the sign window, round corners up. On the side with the cab at your left it is the window nearest the cab; on the other side, the farthest from it. B cars the same, from the No. 1 end |
| MTA logo | 2 | Between the No. 1 end and the first doors: 5.5 mm from the door frame, 1.2 mm below the small light housing |
| Car number | 4 | All 1.5 mm below the drip rail. One just past the first doors from the No. 1 end, 0.2 mm from the frame; one past the last doors, 1.9 mm from the frame |
| US flag | 2 | 0.4 mm below the car number past the last doors, lined up with it. Stars at your left on both sides of the car |

The paper sheets below show the same positions at full size. The side signs all say BROADWAY LOCAL; the text is
`SIDE_TEXT` in the script, up to 15 characters.

## Paper-sided version
![A car with paper sides and front](docs/paper.jpg)

`paper_shell` (or `paper_shell_front` + `paper_shell_rear`) replaces the detailed shell: the same
outline and mounts, but with smooth, closed sides and cab front for printed paper, which is glued on.
The roof and blind ends stay bare plastic, so they keep the air conditioning grilles and the recessed
end doors: one on the A car, two on the B car. Those doors are closed and smooth, for the end door
decals: the recess is 9.3 x 23.9 mm, and the paper is 0.15 mm smaller all round. The doors sit 2.9 mm back. The top of the recess is a 9.3 mm bridge that
needs no supports. The roof and end platforms still do (see "Supports"): there is no ceiling inside, as it could not be seen.

`paper/R46_decals_6194.pdf` is a complete A-B-B-A set, **6194-6195-6197-6196**, on two US Letter
landscape sheets. Print at 100% and check the ruler on the sheet. Cut along the thin outlines, cut the
slots for the thresholds, glue the sides first, then the front and the end doors. For another set:

    python3 paper/decals.py 5482      # needs pycairo; writes paper/R46_decals_5482.pdf
    python3 paper/decals.py 5482 --cut magenta --cut-width 0.3

The route (R, Broadway Local) comes from the 2019-2021 sheets: `lcd_R_broadway_local.png` for the
sides, and the letter in `front()` for the cab. One set needs 2 A shells and 2 B shells.
The rear halves of A and B are the same part.

## Interior
![Interior of the A car, cab at the left](docs/interior.jpg)

`interior` is a tray with all the seats, windscreens, the cab bulkhead with its door, the
operator's seat and the hand brake. The cab is open across the full width of the car, and follows videos of the real one. The A car has 70 seats and the B car 76, as on the real cars. It fits the detailed
shell and the existing chassis; neither had to change. (It fits the paper-sided shell too, but cannot be seen there.)

### The loose corner pieces
Four small pieces go with each interior, two at each end of the car. They are in their own files, `A_seats` and `B_seats`, so that they
can be placed anywhere on the bed; the `interior` files are the tray alone. They sit on top of the screw blocks in the corners of the shell. The blocks would hit them on the way down if they were
part of the tray. **Left and right are always as seen facing forward**, toward the No. 1 (cab) end.

| Piece | Files | Goes at |
|---|---|---|
| Operator's console, with the controller handle and gauges | `A_seats` | No. 1 end, right |
| Tall thin panel with the brake lever: the cab's front wall beside the storm door, closing off the route sign | `A_seats` | No. 1 end, left |
| Two pairs of seats, mirror images | `B_seats` | No. 1 end, one each side |
| Two single seats, mirror images | `A_seats` and `B_seats` | No. 2 end, one each side: the third seat of each bench, next to the end wall |

**If the seats look short, count the loose pieces too.** The tray alone shows 68 seats for the A car and 70 for
the B car, and the seats at the ends seem to be missing. They are the loose pieces in the `seats` files:

| Seats | On the tray | On loose pieces | Total |
|---|---|---|---|
| A car, No. 1 end, behind the cab | 4 | 0 | 4 |
| A car, between the first and last doors | 60 | 0 | 60 |
| A car, No. 2 end | 4 | 2 | 6 |
| **A car** | **68** | **2** | **70** |
| B car, No. 1 end | 6 | 4 | 10 |
| B car, between the first and last doors | 60 | 0 | 60 |
| B car, No. 2 end | 4 | 2 | 6 |
| **B car** | **70** | **6** | **76** |

At the No. 1 end of the B car, each side has three seats along the wall, then a pair with its back to the end wall beside the
door. At the No. 2 end of both cars, each side has three seats along the wall and nothing else: two on the tray, and the loose third one.

**The two single seats are not spares.** Each is the third seat of a three-seat bench at the No. 2 end, the one right against the
end wall. The two nearest the side door are on the tray, and the single lands beside them when the shell goes on. Without the
singles that end has two seats per side instead of three. They are separate because the screw blocks are part of the shell and sit right under those
seats: if they were on the tray, the shell could not come down over them.

The console and tall panel each stand above a matching foot on the tray. All four pieces are for looks only and can
be left out.

### Fitting it
1. Hold the shell upside down. There is a screw block in each corner, on either side of the end door (and two more in the doorways, which stay bare). Glue the corner pieces onto
   the blocks, on the side that faces the roof, straight sides against the car side.
   - **Single seats** (No. 2 end, both cars): raised divider toward the end wall, open side toward the bench they complete.
   - **Pairs** (No. 1 end, B car): backs to the end wall.
2. Set the tray on the chassis (glue or double-sided tape) and lower the shell over it.

Print with the 0.4 mm nozzle, 0.12 mm layers and the Arachne wall generator, flat on the floor side, no supports. An interior test-printed with the 0.4 came out very well
(it was from before the cutouts at the middle doors). With an interior, keep to the screw
lengths under "Screws": longer ones reach the seats or lift the tray. The eight small holes along the aisle take 0.5 mm wire for the stanchions. As in the real car, the six middle ones alternate
left and right of the center line. From the underside of the tray to the ceiling is 25.9 mm, and 24.5 mm for the two end ones: cut the wire a little shorter.

## Wheels
![The clip-in truck as printed, with a wheelset going in; the glued and the screwed wheelset](docs/clips.jpg)

There are two trucks. They look the same from outside and screw to the car the same way, so any car can have either.

| Truck | Wheels for it | To put together |
|---|---|---|
| **`truck_clip`**, the easy one: the axles snap into bearings between the wheels | `wheels_hollow`: 4 wheels, 2 hollow axles | four M2 x 6 screws per truck, the same as in the rest of the car |
| | `wheels_solid`: 4 wheels, 2 solid axles | glue |
| **`truck`**: the axle ends turn in cups in the sideframes | bought metal wheelsets, the best runners | nothing |
| | `wheels`, on 0.041" lock wire, for a shelf model | wire |

### Clip-in wheels
The bearings, wheels and axles come from [the LIRR M3 model](https://github.com/jsoltren/lirr_mnr_m3), and its printed wheelsets fit here too. Print two trucks and two
sets of wheels per car.
1. **Screwed (`wheels_hollow`):** trim the brim off the axles. Hold an axle against the back of a wheel, the side with the flange, and drive an M2 x 6 pan head screw through the wheel into it.
   Do the other end. Stop as soon as the screw is snug. The length of the axle sets the gauge, 14.4 mm between the backs of the wheels.
2. **Glued (`wheels_solid`):** trim the brim off the axles. Put a drop of glue in the recess in the back of a wheel and push the axle in until it stops; do the other wheel.
   The bottoms of the recesses set the gauge, 14.4 mm. Check that the wheels run true before the glue sets.
3. Press each wheelset into the truck from below until the axle clicks into both clips. It should spin freely. To take it out, pull it straight down.
4. Push the truck screw through the thin skin in the middle of the truck, and screw the truck to the chassis.

- **To adjust:** if axles fall out, raise `clip_grip` in `r46.scad` by .04 at a time; if they are hard to push in, lower it; over .4 the clips may break. If the glued axles are too loose or tight in the wheels, change `axle_fit`.
- The first clips and recesses printed for the M3 were too loose. These are its newer, tighter ones. They have not been printed in an R46 truck yet, so try one truck and one set of wheels first.
- Do not mix parts of `wheels_solid` and `wheels_hollow`: the axles differ in length.
- Metal wheelsets do not fit `truck_clip`: their axles are too thin for the clips.

### Wheels for the other truck
![The other truck, with metal wheels](docs/truck.jpg)

**Metal, to run it:** buy 4 metal HO 33" wheelsets per car, with RP-25 code 110 wheels and pinpoint
axles about 1.015" (25.8 mm) long. Kadee #520 is one candidate (a retailer lists its axle at
1.018"). InterMountain lists 1.006", which will be looser. Spread the sideframes gently and snap
the axles into the cups. If your axles differ, set `axle_len` to the measured length.
33" is 0.3 mm smaller than the real car's roughly 34" wheels.

**For a shelf model:** print `wheels.stl` twice per car, once for each truck. **There are no axles in the file.** The two tall tubes are
spacers: they are thicker than the holes in the wheels on purpose, and go between the wheels, not through them. The axles are pieces of
0.041" (1.04 mm) lock wire, which pass through everything. This has been built, before the hubs were added, and works well.

| In one `wheels.stl` | Qty | Size (mm) |
|---|---|---|
| wheel | 4 | 9.6 tread, 11 over the flange, 1.8 hole; the hub stands 1 mm out from the face |
| spacer tube | 2 | 3.6 outside, 2.0 hole, 14.4 long |
| axle, **not in the file**: 0.041" lock wire | 2 | about 25 long |

            truck side                                  truck side
                 <- hub | wheel | spacer tube 14.4 | wheel | hub ->
                 wire axle, about 25, straight through all of them

1. Cut two straight pieces of wire about 25 mm long and file the ends smooth. By the model, 25.2 mm fills the space between the
   cups exactly; trim to suit your print.
2. Slide on a wheel, a tube and a wheel. The flanges (the larger rims, flat on the bed when printed) face inward, against the tube; the
   dished faces with the hubs look outward. The tube sets the distance between the wheels.
3. Spread the sideframes gently and slide the ends of the wire into the cups. The hubs keep the wheels centered, so no glue is needed.

The hubs take up 2 mm of the side play, 1 mm at each wheel. By the model that leaves 1.1 mm at each side. If your wheels still wander, raise
`hub_out` in `r46.scad`; keep it under 2, so that the wheels still turn.

Do not use 1.75 mm filament for the axles: the printed holes come out too tight for it.

Printed flanges are too rough to run well. Metal wheelsets come assembled and need none of this.

## Printing (Bambu X1C)
### The quick way: one plate per car
`plates/R46_A_B.3mf` is a Bambu Studio project with everything placed and set up: plate 1 is a whole A car, plate 2 a whole B car. Each has the detailed shell, chassis,
interior, loose seats, two `truck_clip`, two sets of `wheels_hollow`, and a `coupler_hook`. You add the screws and glazing.

| Plate | Time | Plastic |
|---|---|---|
| 1, A car | 7.2 h | 99 g |
| 2, B car | 7.0 h | 99 g |

1. Open it with Bambu Studio 2.9.2 or later, as a project, not "import geometry only". Do not use auto-arrange or auto-orient: the long parts only just fit, at 27 degrees.
2. Check the plate type. It is set to **Smooth PEI Plate / High Temp Plate** with the bed at 65 C, which is how we set up a Garolite (G10) plate; let it warm up for 10 minutes.
   For another plate, choose it from the list, and for smooth PEI itself put the bed back to 55 C, the profile's own value.
3. Slice, look at the preview, print.

What is set in it, for the 0.4 mm nozzle, "0.12mm Fine" and Bambu PLA Basic:
- Arachne walls everywhere, and 3 walls for the shell.
- 5 mm brims: outer for the chassis, interior and axles, outer and inner for the shell. None on the trucks, wheels and seats.
- Supports for the shell only: tree, on build plate only, "Support critical regions only", plus **a line of supports down the middle of the ceiling**. That line comes from the part
  "middle support" inside each shell, a support enforcer: delete it, or change its size, as you like. With it no line of the ceiling hangs free for more than 10 mm;
  without it, 22-26 mm. It is in pieces that stop 1.2 mm short of each step in the ceiling: if they get closer than about 1 mm, the slicer supports the full width at the ends.

It slices without warnings, but has not been printed yet. One failed part can spoil the whole plate, so try a truck and a set of wheels first. `plates/make_plate.py` rebuilds
the project from the STLs; the reasons for the layout are in RESEARCH.md, "One plate per car".

### Part by part
- The one-piece shell fits the 256 mm bed diagonally, so there is no joint to hide. Do not let
  auto-arrange turn it.
- **Everything is printed with the 0.4 mm nozzle:** 0.12 mm layers and the Arachne wall generator, with 3 walls for the shells. The raised trim is made for it, 0.45 mm wide and 0.35 high.
- Put a 5 mm brim on the big parts: "Outer brim only" for the chassis and interior, "Outer and inner brim" for the shell. Where a brim would run off the bed the slicer cuts it off there, which is fine.
- Arachne matters most for the interior and seats. The raised dividers between the seats are 0.3 mm thick, narrower than the nozzle's line. In the slicer, Arachne gives them
  plastic (slightly too thick), while the profile's own "Classic" walls skip parts of them. Look at them in the preview.
- ABS shrinks more and may warp on the long diagonal: add a brim, or print the halves.
  Print shell and chassis in the same material so they shrink together.
- Print one truck and `stl/A_shell_test.stl` (`part="shell_test"`) before committing to a full shell. The test piece is 51 mm of the
  A car: a window with a bar, a destination sign window, a pair of doors and both ceiling heights. It takes 25-30 minutes and 8 g.
  Print it without supports, to see whether the window bars and ceiling come out clean.

### Supports
From slicing the files in Bambu Studio 2.9.2 with its own X1C profile "0.12mm Fine" for the 0.4 mm nozzle,
in Bambu PLA Basic. Print every part the way its STL lies: the trucks are upside down on purpose.
**Most of this has not been test-printed.** The interior has, without supports.

| Part (A and B alike) | Supports |
|---|---|
| `shell`, `shell_filled` and their halves | Tree (auto), on build plate only, "Support critical regions only" |
| `paper_shell`, `paper_shell_front`, `paper_shell_rear` | Tree (auto), on build plate only |
| `chassis`, `chassis_front` | None |
| `chassis_rear` | Tree (auto): the lap joint only |
| `truck_clip` | None |
| `truck` | Tree (auto), on build plate only |
| `interior`, `interior_front`, `interior_rear`, `seats` | None |
| `wheels`, `wheels_solid`, `wheels_hollow` | None; add a brim for the two thin tubes or axles |
| `shell_flat`, `paper_shell_flat` and their halves | Normal (auto), Snug, on build plate only, support/object xy distance 0.8 mm |
| `spacers`, `shell_test` | None |
| `A_assembled`, `B_assembled` | Tree (auto), build plate only **off**, "Support critical regions only" |

Leave the other support settings at the profile's defaults, including the threshold angle.

**Detailed shells.** The built-in ceiling holds up the roof, so the only supports are 1.5-3.5 mm tall, under the end platforms, the eight screw
blocks (corners and doorways) and the floor of the recessed end doors. Scrape the blocks and that floor flat afterwards: the chassis seats against them.
- Do turn on "Support critical regions only": without it the slicer also props up parts that can bridge, and `A_shell` takes about twice as long.
- With no supports at all, Bambu Studio warns of a floating cantilever.
- Use 0.12 mm layers. At 0.20 mm Bambu Studio fills the whole inside with trees, even with "Support critical regions only":
  about 1.4 h and 29 g more.
- On the one-piece `A_shell` it may also put one tree under a window bar in the middle of the car. That is rounding in the slicer: it comes and goes when
  the model is turned by a hair. It takes a minute and does no harm.
- **Window bars.** Four of the six windows have a bar 0.7 mm tall that bridges 16.5 mm, held only at its ends; the sign boxes in the other
  two have the same span along the bottom. The settings above leave these unsupported. If they sag on the test piece, paint the undersides of all
  six as "enforce" with the support painting tool, keeping the other settings. That adds about 15 minutes at 0.20 mm layers, or 25 at 0.12 mm.
  Take the trees off gently.
- **Ceiling.** It bridges 23-27 mm across the car. Some sag shows only from inside: there is about 3 mm of roof above it.
  To be safer, support the middle with a strip of support enforcer 6 mm wide, as in the project above: about an hour and 7 g more, and no bridge longer than 10 mm.

**Flat shells.** The supports fill only the recess, 3.6 mm tall, and come out through the open bottom. They add about 15 minutes and 8 g.
- Do set the xy distance: at the default 0.35 mm, thin strands of support also go up into the screw holes.
- Do not use tree supports: they take about 1.5 h instead.
- They can also be printed with supports off. Then check in the preview that the lines of the recess roof run across the car.

**Paper shell.** The trees hold up the whole roof: about 40% of the plastic and half of the printing time.
- Do not use "Support critical regions only" on this one: it leaves the roof unsupported. To avoid the trees, print `paper_shell_flat`.
- Pull the trees out through the open bottom. The roof can stay rough inside, but scrape the undersides of the ledges, screw blocks (corners and doorways) and end door floors flat.

**Chassis.** Only `chassis_rear` needs support: the lap tongue, 12 mm long, hangs 1 mm above the bed. Scrape its face flat
before gluing. The one-piece chassis has no lap, so it needs nothing.

**Trucks.** Both files lie upside down, ready to print, on the flat tops of the sideframes. Until December 30, 2026, `truck.stl` was the right way up and had to be turned over in the slicer.
- `truck_clip` needs no supports: its inner frame stands on the bed too. Only the plate in the middle is a bridge, 8.8 mm wide. A skin 0.25 mm thick closes the screw hole there, so that
  the bridge is unbroken: the screw goes through it. If the plate sags, scrape it flat, as the chassis turns on it.
- `truck` needs supports, because its middle starts 2.4 mm above the bed.
- The supports touch only the top of the bolster and the motors, not the visible sideframes.
- Sand the top of its bolster flat afterwards: the chassis turns on it.

**Assembled cars.** Turn them 45 degrees to fit the bed. Many supports stand on the seats and floor and stay inside for good, in view
through the windows. With "on build plate only", some overhangs get no support at all. The ceiling holds up the
roof, so "Support critical regions only" is enough. Without that setting, count on 118-119 g and 10 h.

**ABS.** `chassis_rear` was also sliced in Bambu ABS: the supports are the same. The profile does not
accept the Cool Plate; use the Textured PEI plate.

| With these supports | Plastic, time |
|---|---|
| `shell` | 44 g, 2.5 h |
| `shell_front` / `shell_rear` | 21 g, 1.4 h / 23 g, 1.4 h |
| `paper_shell` | 66 g, 5.2 h |
| `chassis` | 22 g, 1 h |
| `truck`, each | 2.7 g, 15 min |
| `truck_clip`, each | 3.2 g, 16 min |
| `interior` | 16 g, 1.2-1.4 h |
| `interior_front` / `interior_rear` (A car) | 7 g, 45 min / 10 g, 50 min |
| `seats` | 1 g, 13-16 min |
| `wheels`, for one truck | 1.4 g, 8 min |
| `wheels_solid`, for one truck | 1.5 g, 11 min |
| `wheels_hollow`, for one truck | 1.3 g, 7 min |
| `A_assembled`, `B_assembled` | 98-99 g, 7 h |

These are Bambu Studio's estimates; the printer's start-up adds 8-10 minutes per plate. Shells, interiors and seats are with Arachne, as above, and shells with 3 walls; the rest use the profile's own walls.

### With a 0.2 mm nozzle
Not needed, and we do not use it. Export the shells again with `-D nozzle=0.2` for finer trim, 0.25 mm wide and 0.22 high; the interiors and seats are the same for both. The supports are as above, but
turn on "Support critical regions only" for `chassis_rear` and `truck` too. In the profile "0.10mm Standard" everything takes two to four times as long: a `shell` 8 h, a `paper_shell` 11.5 h,
a `chassis` or an `interior` 3 h.

## Accuracy
Main dimensions are from an NYCT datasheet; other detail is measured from photos. See RESEARCH.md.
- `docs/chassis_labels.pdf` names every part of the chassis and truck, with the evidence for each. Its script
  `docs/chassis_labels.py` redraws it from the STLs.
- Underfloor equipment is placed from side photos, to about 10 in on the real car. The grids and air tank are certain;
  what most of the boxes are is not. A and B cars share one chassis, although the real ones differ somewhere.
- Guessed: how far the underfloor boxes reach inward, traction motors.
- Left smooth for decals: route sign, destination signs, car numbers, MTA roundel. See "Decals for the detailed shells".
- Raised lines on the sides are 0.18 mm taller than drawn, with a sloped underside, so that they print without hanging in the air.
- Left out: safety chains, spring hoses, wipers, tread-plate texture. Brackets are there.
- `docs/pictures.py` redraws the pictures in this file from the STLs. It needs Blender. The family photo also needs the M3 project, in `../lirr_m3` or the folder `$M3`.

## License
- **Models and documents** (`stl/`, `docs/`, the PDFs, README and RESEARCH): CC BY 4.0, see `LICENSE`.
- **Code** (`r46.scad` and the Python scripts): MIT, see `LICENSE-CODE`.
- **Exception:** `paper/lcd_R_broadway_local.png` is adapted from the photo
  ["From the R Train td (2018-09-19) 05 - Broadway Local"](https://commons.wikimedia.org/wiki/File:From_the_R_Train_td_(2018-09-19)_05_-_Broadway_Local.jpg)
  by Tdorante10, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/): cropped, straightened and recolored. That image, the paper sides that use it
  (`paper/R46_decals_6194.pdf`) and the picture of them (`docs/paper.jpg`) are CC BY-SA 4.0 instead. The waterslide sheet does not use it.
- **Not covered:** the logos and names of the MTA and New York City Transit are trademarks of the Metropolitan Transportation Authority. The decals are
  for your own models. This project is not connected with or endorsed by the MTA.
