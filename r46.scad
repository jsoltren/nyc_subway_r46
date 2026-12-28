// NYC Subway R46 (Pullman-Standard, 1975-78), as rebuilt 1990-92.
// Parametric HO model for 3D printing. Output is in millimetres.
//
// Prototype dimensions are in INCHES and pass through s().
// Mechanical things (walls, clearances, screws) are in real MILLIMETRES.
//
// Axes: X along car (cab end at 0), Y across, Z up from top of rail.

/* [What to render] */
part = "assembly"; // [assembly, shell, shell_front, shell_rear, chassis, chassis_front, chassis_rear, truck]
car  = "A";        // [A:A car (cab), B:B car (no cab)]
route      = "A";
car_number = "5684";

/* [Printing] */
scale_ratio = 87.1;
wall   = 1.2;   // shell thickness
clr    = 0.25;  // chassis-to-shell clearance, per side
relief = 0.28;  // height of raised trim
line   = 0.40;  // narrowest raised or engraved line

/* [Hardware] */
axle_len    = 25.8; // pinpoint axle, tip to tip (1.015 in)
wheel_d     = 9.6;  // 33 in HO wheel tread
screw_pilot = 1.7;  // M2 self-tapping
screw_clear = 2.4;
screw_head  = 4.4;

/* [Hidden] */
$fn = 32;
e = 0.01;
function s(in) = in * 25.4 / scale_ratio;

// ---- Prototype dimensions (inches) ----
L       = 896.5;  // 74' 8.5" over anticlimbers      [published]
H       = 145;    // 12.08 ft                        [published]
door_w  = 50;     //                                 [published]
z_floor = 45;     // 3.76 ft platform height         [published]
half_w  = 58.75;  // 10 ft is over the door sills    [published]
truck_c = 648;    // 54 ft truck centres             [unverified]
wheelb  = 82;     // 6 ft 10 in truck wheelbase      [unverified]
// Everything below is scaled from photographs.
z_sill  = 36;
z_belt  = 78;
z_eave  = 131;
antic   = 2.5;    // anticlimber projection
door_dx = 218;    // side door spacing
door1   = car == "A" ? 133 : (L - 3*door_dx)/2;
doors   = [for (i=[0:3]) door1 + i*door_dx];
wins    = [for (i=[0:2]) door1 + (i+.5)*door_dx];
door_z  = [z_floor, 122];
win_w = 54; win_z = [85, 118];

x_split = doors[1] + 49;            // joint: blank wall between door and window
floor_t = 2.0;                      // chassis thickness, mm
z_cb    = s(z_floor) - floor_t;     // chassis underside, mm
trucks  = [(L-truck_c)/2, (L+truck_c)/2];

// ================= Body envelope =================
// Section narrowed by d each side, with roof crown at height h.
module section(d, h, g, zb) {
  half = concat(
    [[half_w-.6, zb], [half_w-.6, z_sill], [half_w, 47], [half_w, z_belt], [53.2, z_eave-3]],
    [for (a=[0:7.5:90]) [52.6*pow(cos(a),.7), z_eave + (h-z_eave)*pow(sin(a),.85)]]);
  pts = [for (p=half) [s(max(p[0]-d, .02)), s(p[1])]];
  offset(delta=g) polygon(concat(pts, [for (i=[len(pts)-1:-1:0]) [-pts[i][0], pts[i][1]]]));
}
// Bonnet: [distance back from face, narrowing per side]
nose = [[0,26],[.6,16],[1.8,9],[3.5,5],[6,2],[9,.6],[13,0],[18,0],[24,0],[32,0],[40,0]];
function crown(u) = 135 + (H-135)*sqrt(1-pow((40-u)/40,2));

// Complete convex envelope, grown (+) or shrunk (-) by g mm.
module body(g=0, zb=z_sill) {
  hull() for (n=nose) {
    x = s(antic+n[0]) - g*(1-n[0]/40);
    for (xx=[x, s(L)-x])
      translate([xx,0,0]) rotate([90,0,90]) linear_extrude(e, center=true)
        section(n[1], crown(n[0]), g, zb);
  }
}

// ================= Helpers =================
module rrect(w, h, r) offset(r) offset(-r) square([w,h], center=true);
// Child 2D shape (car-side view, mm) pushed through both walls / one wall
module both_sides() rotate([90,0,0]) linear_extrude(60, center=true) children();
module one_side(k) translate([0,k*15,0]) rotate([90,0,0]) linear_extrude(30, center=true) children();
// Child 2D shape (end view) pushed through the end wall. end 0 = cab end
module on_end(end, depth=5)
  translate([end==0 ? -2 : s(L)+2-depth, 0, 0]) rotate([90,0,90]) linear_extrude(depth) children();
module ring(t) difference() { offset(t) children(); children(); }

// ================= 2D outlines =================
module door_2d() translate([0, s((door_z[0]+door_z[1])/2)]) rrect(s(door_w), s(door_z[1]-door_z[0]), s(2.5));
module door_win_2d() for (k=[-1,1]) translate([k*s(12.3), s(101)]) rrect(s(14), s(35), s(3));
module win_2d() translate([0, s((win_z[0]+win_z[1])/2)]) rrect(s(win_w), s(win_z[1]-win_z[0]), s(4));
module cabwin_2d() translate([s(38), s(100)]) rrect(s(22), s(40), s(4));
module face_win_2d(k) scale([k,1]) offset(s(3)) offset(-s(3))
  polygon([[s(23.5),s(86)],[s(49.5),s(86)],[s(46.5),s(126.5)],[s(23.5),s(126.5)]]);
module storm_2d() translate([0,s(88.5)]) rrect(s(32), s(84), s(2.5));
module storm_win_2d() translate([0,s(106)]) rrect(s(24), s(41), s(3));
module sides_open_2d() {
  for (d=doors) translate([s(d),0]) door_2d();
  for (w=wins)  translate([s(w),0]) win_2d();
  if (car=="A") cabwin_2d();
}

// ================= Shell =================
module side_trim() {
  // window and door frames
  intersection() {
    body(relief);
    both_sides() {
      ring(line) sides_open_2d();
      // rib groups below the belt and above the sill, interrupted by doors
      difference() {
        for (z=[48.5, 52, 55.5, 71, 74.5, 78])
          translate([s(24), s(z)-line/2]) square([s(L-48), line]);
        for (d=doors) translate([s(d),0]) offset(s(1.5)) door_2d();
      }
      // drip rail
      translate([s(21), s(z_eave-1.5)]) square([s(L-42), line]);
      // door guide-light housings
      for (i=[0:3]) translate([s(doors[i]+door_w/2+(i==0?36:6)), s(116)]) square(s(4), center=true);
      // seam between bonnet and stainless body
      for (x=[21, L-21]) translate([s(x)-line/2, s(z_sill)]) square([line, s(z_eave-z_sill-1.5)+line/2]);
    }
  }
  // door sills: these are what make the car 10 ft wide
  for (d=doors, k=[-1,1]) translate([s(d), k*(s(60)-.7), s(z_floor-.6)]) cube([s(door_w+2), 1.4, .5], center=true);
  // number plates and MTA roundels
  for (k=[-1,1]) intersection() {
    body(relief);
    one_side(k) {
      translate([s(doors[0]+42), s(113)]) difference() {
        square([s(27), s(10.5)], center=true);
        scale([k==-1?1:-1,1]) text(car_number, size=1.75, font="Liberation Sans:style=Bold", halign="center", valign="center");
      }
      translate([s((doors[0]-door_w/2 + (car=="A"?49:21))/2), s(103)]) circle(d=s(25));
    }
  }
}
module roof_trim() intersection() {
  body(relief);
  union() for (k=[-1,1]) translate([s(45), k*s(33)-line/2, s(134)]) cube([s(L-90), line, 10]);
}
module end_trim(end) {
  cab = car=="A" && end==0;
  intersection() {
    body(relief);
    on_end(end) {
      ring(line) storm_win_2d();
      if (cab) for (k=[-1,1]) {
        ring(line) face_win_2d(k);
        for (y=[31,43.5]) translate([k*s(y),s(66)]) circle(d=s(11));
      }
      // moulded belt line
      for (k=[-1,1]) translate([k*s(37)-s(19), s(75)-line/2]) square([s(38), line]);
    }
  }
  // chain and hose brackets, door grab rails
  intersection() {
    body(.6);
    on_end(end) for (k=[-1,1]) {
      for (z=[53,72,92]) translate([k*s(53),s(z)]) square([s(5),s(5)], center=true);
      for (z=[76,97]) translate([k*s(19.5),s(z)]) square([s(3.5),s(4)], center=true);
      translate([k*s(19.5),s(86)]) square([.5,s(24)], center=true);
    }
  }
  // anticlimber, three ribs
  for (z=[41.5,44,46.5]) translate([end==0 ? 0 : s(L)-1.6, -s(24.5), s(z)-.25]) cube([1.6, s(49), .5]);
  translate([end==0 ? s(antic)-.35 : s(L-antic)-1.25, -s(24.5), s(40.6)]) cube([1.6, s(49), s(6.8)]);
}
module end_cuts(end) {
  cab = car=="A" && end==0;
  on_end(end) storm_win_2d();
  // storm door outline, engraved
  difference() { on_end(end) ring(line) storm_2d(); body(-.3, 20); }
  if (cab) {
    on_end(end) face_win_2d(1);     // operator's window, open
    // route sign window (right side, seen from the front): recessed panel with raised bullet
    difference() {
      on_end(end) face_win_2d(-1);
      body(-.7, 20);
      intersection() {
        body(-.35, 20);
        on_end(end) translate([-s(35.5), s(107)]) difference() {
          circle(d=s(20));
          scale([-1,1]) text(route, size=s(12.5), font="Liberation Sans:style=Bold", halign="center", valign="center");
        }
      }
    }
    // lamps: shallow lens seats plus a bore for fibre or an 0402 LED
    for (k=[-1,1], y=[31,43.5]) {
      difference() { on_end(end) translate([k*s(y),s(66)]) circle(d=s(7.5)); body(-.35, 20); }
      on_end(end, 7) translate([k*s(y),s(66)]) circle(d=1);
    }
  }
  // raised centre of the apron, clears the coupler
  on_end(end, 2+s(18)) polygon([[-s(48),0],[-s(48),s(36)],[-s(44),s(40.6)],[s(44),s(40.6)],[s(48),s(36)],[s(48),0]]);
}
module hatch(x) difference() {   // louvred roof hatch behind each bonnet
  translate([s(x),0,s(145)]) cube([s(34),s(54),12], center=true);
  body(-.4, 20);
  intersection() {
    body(-.05, 20);
    for (i=[-3:3]) translate([s(x+i*4.4),0,s(145)]) cube([line+.05,s(60),12], center=true);
  }
}
module shell() difference() {
  union() {
    difference() {
      union() { body(); side_trim(); roof_trim(); for (n=[0,1]) end_trim(n); }
      body(-wall, 20);                                       // hollow
      both_sides() sides_open_2d();                          // doors and windows
      for (n=[0,1]) end_cuts(n);
      hatch(46); hatch(L-46);
    }
    // recessed door leaves
    difference() {
      intersection() { body(-.5); both_sides() for (d=doors) translate([s(d),0]) offset(.15) door_2d(); }
      body(-.5-wall, 20);
      intersection() { body(-wall, 20); translate([0,-50,0]) cube([s(L),100,s(z_floor)+.01]); } // clear the chassis
      both_sides() for (d=doors) translate([s(d),0]) door_win_2d();
      difference() {                                         // meeting line of the leaves
        both_sides() for (d=doors) translate([s(d)-line/2, s(z_floor)]) square([line, s(77)]);
        body(-.8, 20);
      }
    }
    // hopper bars in second and third windows
    intersection() {
      difference() { body(-.2); body(-wall, 20); }
      both_sides() for (i=[1,2]) translate([s(wins[i]), s(108)]) square([s(win_w+1), .6], center=true);
    }
    // ledges the chassis seats against
    intersection() {
      difference() { body(-wall+.2, 20); body(-wall-.9, 20); }
      for (w=wins) translate([s(w), 0, s(z_floor)+.6]) cube([s(58), 60, 1.2], center=true);
    }
    // screw blocks inside each end
    intersection() {
      body(-wall+.2, 20);
      for (x=[0, s(L)-12]) translate([x, -30, s(z_floor)]) cube([12, 60, 3.5]);
    }
  }
  for (x=[8, s(L)-8], k=[-1,1]) translate([x, k*11, s(z_floor)-e]) cylinder(d=screw_pilot, h=5);
}

module side_of(front, x) translate([front ? x-500 : x, -50, -50]) cube([500,100,150]);
module shell_front() union() {
  intersection() { shell(); side_of(true, s(x_split)); }
  // internal collar aligns and glues the halves
  intersection() {
    difference() {
      union() {
        intersection() { body(-wall+.2, 20); side_of(true, s(x_split)); }
        body(-wall-.12, 20);
      }
      body(-wall-1.1, 20);
    }
    translate([s(x_split)-5, -50, s(z_floor)+.3]) cube([10, 100, 100]);
  }
}
module shell_rear() intersection() { shell(); side_of(false, s(x_split)); }

// ================= Chassis =================
module ubox(x, w, y0, y1, zb, n=0) difference() {
  translate([s(x), min(s(y0),s(y1)), s(zb)]) cube([s(w), abs(s(y1-y0)), z_cb-s(zb)+.2]);
  if (n>0) for (i=[1:n]) for (y=[y0,y1])                     // door and grille lines
    translate([s(x+i*w/(n+1)), s(y), s((zb+38)/2)]) cube([.4, .5, s(38-zb-5)], center=true);
}
module chassis() {
  difference() {
    union() {
      intersection() { body(-wall-clr, 20); translate([-1,-50,z_cb]) cube([s(L)+2,100,floor_t]); }
      for (t=trucks) translate([s(t),0,7]) cylinder(d=7, h=z_cb-7+.2);
      // Representative underfloor equipment, not a surveyed layout
      ubox(226, 62,  20,  54, 16, 3);  ubox(226, 40, -54, -22, 18, 2);
      ubox(300, 34,  26,  54, 20, 1);  ubox(278, 70, -54, -18, 15, 5);
      ubox(346, 84,  16,  54, 15, 6);  ubox(362, 50, -54, -26, 19, 2);
      ubox(442, 46,  24,  54, 18, 2);  ubox(424, 78, -54, -16, 15, 4);
      ubox(500, 72,  18,  54, 15, 4);  ubox(514, 38, -54, -24, 20, 1);
      ubox(584, 56,  22,  54, 17, 3);
      ubox(216, 440, -7, 7, 28);                              // centre spine, stiffens the floor
      // air tank
      translate([s(566), -s(40), s(27)]) rotate([0,90,0]) cylinder(d=s(20), h=s(80));
      for (x=[576,628]) translate([s(x), -s(44), s(27)]) cube([s(5), s(8), z_cb-s(27)+.2]);
    }
    for (t=trucks) {
      translate([s(t),0,7]) cylinder(d=screw_pilot, h=8);
      for (k=[-1,1]) translate([s(t+k*wheelb/2),0,z_cb]) cube([14,23,2], center=true); // wheel wells
    }
    for (x=[8, s(L)-8], k=[-1,1]) translate([x, k*11, z_cb-1]) {
      cylinder(d=screw_clear, h=5);
      cylinder(d=screw_head, h=1.8);
    }
    // coupler box seats: .4 deep puts a Kadee-type box near NMRA height
    for (x=[0, s(L)]) {
      translate([x,0,z_cb]) cube([28,9.5,.8], center=true);
      translate([x+(x==0?9:-9),0,z_cb-1]) cylinder(d=screw_pilot, h=5);
    }
  }
}
// Halves joined by a half-lap at mid-car: glue, or two M2 screws
xl = 226+62+6;                       // lap start, in a gap in the equipment
module lap_cut(front) {
  x0 = s(xl)-6; zm = z_cb + floor_t/2;
  if (front) { side_of(false, x0+12); translate([x0,-50,-50]) cube([13,100,50+zm+.05]); }
  else       { side_of(true, x0);     translate([x0-1,-50,zm-.05]) cube([13,100,50]); }
}
module chassis_half(front) difference() {
  chassis(); lap_cut(front);
  for (k=[-1,1]) translate([s(xl), k*3.8, z_cb-8]) cylinder(d=front?screw_pilot:screw_clear, h=20);
}

// ================= Truck =================
// Outside-frame truck for pinpoint wheelsets. Origin: pivot at rail level.
module truck() {
  za = wheel_d/2; wb = s(wheelb); yi = axle_len/2 - 1.0; ft = 2.5;
  difference() {
    union() {
      for (k=[-1,1]) scale([1,k,1]) {
        translate([0,yi+ft,0]) rotate([90,0,0]) linear_extrude(ft) {
          offset(-.5) offset(.5) {
            polygon([[-wb/2-3.6,za+.4],[-wb/2-3.6,za+3],[-6,za+3.2],[6,za+3.2],[wb/2+3.6,za+3],[wb/2+3.6,za+.4],
                     [wb/2-3,za+.4],[5,za-1.6],[-5,za-1.6],[-wb/2+3,za+.4]]);
            for (i=[-1,1]) translate([i*wb/2,za+.3]) square([4.4,4.6], center=true);
          }
        }
        for (i=[-1,1]) {
          translate([i*wb/2, yi+ft, za]) rotate([-90,0,0]) cylinder(d=3, h=.5);       // journal covers
          translate([i*6.6, yi+ft, za+1.5]) cube([2.2,1,2], center=true);             // brake units
        }
        // bolster spring and third-rail shoe beam
        translate([0, yi+ft, za-1]) cylinder(d=2.6, h=3.6);
        translate([-5, yi+ft-.2, za-1.4]) cube([10,1.1,1.1]);
        translate([-1.6, yi+ft-.2, za-2.4]) cube([3.2,2.4,1.1]);
      }
      translate([-4, -yi-.5, za-1.2]) cube([8, 2*yi+1, 7-za+1.2]);                      // bolster
    }
    for (i=[-1,1], k=[-1,1]) translate([i*wb/2, k*(yi-e), za])                         // bearing cups
      rotate([-90*k,0,0]) cylinder(d1=2.3, d2=.3, h=1.12);
    translate([0,0,-1]) cylinder(d=screw_clear, h=20);
    translate([0,0,-1]) cylinder(d=screw_head, h=1+za+.7);
  }
}
module wheelset() rotate([90,0,0]) {          // display only: buy metal ones
  cylinder(d=1.6, h=axle_len-2, center=true);
  for (k=[-1,1]) translate([0,0,k*8.4]) {
    cylinder(d=wheel_d, h=2.6, center=true);
    translate([0,0,-k*.95]) cylinder(d=wheel_d+1.4, h=.7, center=true);
  }
}

// ================= Output =================
module assembly() {
  color("silver") shell();
  color("#444") chassis();
  for (t=trucks) translate([s(t),0,0]) {
    color("#333") truck();
    color("#987") for (k=[-1,1]) translate([k*s(wheelb)/2,0,wheel_d/2]) wheelset();
  }
}
if (part=="assembly")           assembly();
else if (part=="shell")         translate([0,0,-s(z_sill)]) shell();
else if (part=="shell_front")   translate([0,0,-s(z_sill)]) shell_front();
else if (part=="shell_rear")    translate([-s(x_split),0,-s(z_sill)]) shell_rear();
// chassis parts are turned over: flat floor on the bed
else if (part=="chassis")       rotate([180,0,0]) translate([0,0,-s(z_floor)]) chassis();
else if (part=="chassis_front") rotate([180,0,0]) translate([0,0,-s(z_floor)]) chassis_half(true);
else if (part=="chassis_rear")  rotate([180,0,0]) translate([0,0,-s(z_floor)]) chassis_half(false);
else if (part=="truck")         truck();
// interference checks: each should come out empty
else if (part=="check_chassis") intersection() { shell(); translate([0,0,-.02]) chassis(); }
else if (part=="check_insert")  intersection() { shell(); translate([0,0,-3]) chassis(); }
else if (part=="check_joint")   intersection() { shell_front(); translate([.02,0,0]) shell_rear(); }
else if (part=="check_lap")     intersection() { chassis_half(true); translate([.02,0,0]) chassis_half(false); }
else if (part=="check_swing")   intersection() {
  union() { translate([0,0,.02]) chassis(); shell(); }
  for (t=trucks, a=[-12,0,12]) translate([s(t),0,0]) rotate(a) {
    truck(); for (k=[-1,1]) translate([k*s(wheelb)/2,0,wheel_d/2]) wheelset(); }
}
