// NYC Subway R46 (Pullman-Standard, 1975-78), as rebuilt 1990-92.
// Parametric HO model for 3D printing. Output is in millimetres.
//
// Prototype dimensions are in INCHES and pass through s().
// Mechanical things (walls, clearances, screws) are in real MILLIMETRES.
//
// Axes: X along car (No. 1 / cab end at 0), Y across, Z up from top of rail.
// Seen from outside at y<0 the cab is on the left; at y>0 it is on the right.

/* [What to render] */
part = "assembly"; // [assembly, shell, shell_front, shell_rear, paper_shell, paper_shell_front, paper_shell_rear, interior, interior_front, interior_rear, seats, chassis, chassis_front, chassis_rear, truck, wheels, truck_clip, wheels_solid, wheels_hollow, display, coupler_bar, coupler_hook, shell_filled, shell_filled_front, shell_filled_rear, shell_flat, shell_flat_front, shell_flat_rear, paper_shell_flat, paper_shell_flat_front, paper_shell_flat_rear, spacers, shell_test]
car  = "A";        // [A:A car (cab), B:B car (no cab)]

/* [Printing] */
nozzle = 0.4;   // [0.4, 0.2]
scale_ratio = 87.1;
wall   = 1.3;   // shell thickness
clr    = 0.25;  // chassis-to-shell clearance, per side
line   = nozzle < 0.3 ? 0.25 : 0.45;  // narrowest raised or engraved line
relief = nozzle < 0.3 ? 0.22 : 0.35;  // height of raised trim
plate_angle = 45;                     // one-piece parts lie diagonally on a 256 mm bed

/* [Hardware] */
axle_len    = 25.8; // pinpoint axle, tip to tip (about 1.015 in)
wheel_d     = 9.6;  // 33 in HO wheel tread
rod_d       = 1.75; // printed display wheels: bore, less clearance. Loose on 0.041" (1.04 mm) lock wire
hub_out     = 1.0;  // printed display wheels: how far the hub stands out from the face, to center the set in the truck
clip_grip   = 0.32; // truck_clip: how much narrower than the axle the mouth of its bearings is. More holds the axle tighter; over .4 the clips may break
axle_fit    = 0.12; // wheels_solid: how much wider than the axle the recess in the back of a wheel is, where it grips
head_sink   = 0.7;  // wheels_hollow: how far below the face of the wheel the screw head sits
screw_pilot = 1.7;  // M2 self-tapping
screw_clear = 2.4;
screw_head  = 5.6;  // pocket for a 5 mm pan head
screw_grip  = 2.7;  // plastic under the head of a shell screw: an M2 x 6 then ends inside the 3.5 mm screw block

include <couplers.scad>             // gap, x_pin, coup_fit and leaf_t are set there

/* [Hidden] */
$fn = 64;                           // for circles and rounded corners; the body has facet_deg
e = 0.01;
function s(in) = in * 25.4 / scale_ratio;
function s_in(mm) = mm * scale_ratio / 25.4;

// ---- Prototype dimensions (inches) ----
// [D] = dimensioned on the NYCT datasheet, [d] = scaled from its drawing,
// [P] = measured from photographs. See RESEARCH.md.
L       = 896.5;  // 74' 8-1/2" over anticlimbers          [D]
H       = 145.5;  // 12' 1-1/2"                            [D]
half_w  = 58.5;   // 9' 9" body                            [D]
sill_w  = 60;     // half of 10' 0" over thresholds        [D]
antic   = 8.75;   // anticlimber beyond body, each end     [D: (74'8.5"-73'3")/2]
z_floor = 46;     // 3' 10"                                [D]
door_w  = 50;     // 4' 2" x 6' 3" opening                 [D]
door_h  = 75;
door_dx = 218.25; // 18' 2-1/4" door spacing               [D]
door1   = antic + 129.75;   // 10' 9-3/4" from No. 1 body end [D]
truck_c = 648;    // 54' 0"                                [D]
wheelb  = 82;     // 6' 10"                                [D]
z_sill  = 34;     // bottom of side skirt                  [d]
z_apron = 39;     // underside of the raised apron         [d]
z_drip  = 125.5;  // drip rail                             [d]
x_joint = 30;     // bonnet to stainless joint, from the anticlimber [P]
win_w = 57.5; win_z = [85, 117]; z_bar = 107;           // glass; bar [P]
belts = [54.7, 74];                                      // bonnet mouldings [P]
doors   = [for (i=[0:3]) door1 + i*door_dx];
wins    = [for (i=[0:2]) door1 + (i+.5)*door_dx];
// 8 center stanchions, [x, y] inches, from a video and a photo: the end ones on the center line, the
// others alternately left and right of it, facing the No. 1 end
poles   = concat([[doors[0]-29, 0]], [for (i=[0:2]) each [[doors[i]+52, -8.5], [doors[i+1]-52, 8.5]]], [[doors[3]+29, 0]]);

x_split = doors[1] + 53;            // joint: blank wall between door and window
floor_t = 2.0;                      // chassis thickness, mm
z_cb    = s(z_floor) - floor_t;     // chassis underside, mm
z_coup  = 11.52;                    // coupler box seat, mm: Kadee-type box near NMRA height
trucks  = [(L-truck_c)/2, (L+truck_c)/2];
x_scr   = 9;                        // shell screws, mm from each end
// and one at the second door on the left, one at the third on the right: [door, mm from its middle, y in mm]. Both are clear of
// what hangs under the floor; at the other two doorways a screw would go through the equipment
mid_scr = [[1,0,-6.6], [2,0,11.8]];
function is_cab(end) = car=="A" && end==0;
function viewer_left(end) = end==0 ? 1 : -1;                 // sign of y at the left of someone facing that end

// ================= Body envelope =================
// The body is the hull of points lying on three surfaces per end: the bowed
// face, the sides, and the domed roof. Each point carries its surface normal,
// so body(g) is a true offset and the wall stays even through the dome.
// The surfaces are smooth curves through the measured points, not straight lines between them.
facet_deg = 4;                      // the curves turn by about this much, at most, from one facet to the next
z_sh  = 129;                        // top of the straight side, start of the shoulder
w_sh  = 54.6;
roofR = 127.5;                      // roof arc: 12" rise over 9' 0"
bow   = 276;                        // face plan curve, x = y^2/bow
face_n = 11.5;                      // side narrowing at the edge of the face
function cr(a,b) = a[0]*b[1]-a[1]*b[0];
function unit(v) = v/norm(v);
function bez(a,b,c,t) = a*(1-t)*(1-t) + b*2*t*(1-t) + c*t*t;
function meet(a,da,b,db) = a + da*cr(b-a,db)/cr(da,db);       // where the tangents at a and b cross
// Curve through points p with directions d: a parabola between each two, in steps of deg
function curve(p, d, deg) = concat([for (i=[0:len(p)-2]) let(n=ceil(abs(asin(cr(d[i],d[i+1])))/deg))
  for (j=[0:n-1]) bez(p[i], meet(p[i],d[i],p[i+1],d[i+1]), p[i+1], j/n)], [p[len(p)-1]]);

// Side: leans in above the belt and below the floor, the bends rounded over 6" each way
lean = [1.5/16, (half_w-w_sh)/(z_sh-78)];  rb = 6;
side_tab = [[z_sill,half_w-1.5], [50-rb,half_w-lean[0]*rb], [50,half_w-lean[0]*rb/4], [50+rb,half_w],
            [78-rb,half_w], [78,half_w-lean[1]*rb/4], [78+rb,half_w-lean[1]*rb], [z_sh,w_sh]];
function sidew(z) = lookup(z, side_tab);
// Roof section, from the shoulder to the center line
function arc(y) = H - roofR + sqrt(roofR*roofR - y*y);
y_arc = 48.5;                       // where the shoulder runs into the roof arc
a_arc = asin(y_arc/roofR);
n_arc = ceil(a_arc/(facet_deg*.75));
roofp = concat(curve([[w_sh,z_sh],[y_arc,arc(y_arc)]], [unit([-lean[1],1]),[-cos(a_arc),sin(a_arc)]], facet_deg),
               [for (i=[n_arc-1:-1:0]) let(y=roofR*sin(a_arc*i/n_arc)) [y,arc(y)]]);
nr = len(roofp)-1;
function rp(i) = i<0 ? roofp[0]-norm(roofp[1]-roofp[0])*unit([-lean[1],1]) : i>nr ? [-roofp[2*nr-i][0], roofp[2*nr-i][1]] : roofp[i];
// Corner in plan: [distance back from the face centre, half width], from the edge of the face to the bonnet joint
corner_p = [[8,half_w-face_n],[8.8,49.2],[9.8,51.4],[11,53.2],[13,55],[16,56.7],[x_joint-antic,half_w]];
corner_d = [for (i=[0:len(corner_p)-1]) i==0 ? unit([2*(half_w-face_n)/bow,1]) : i==len(corner_p)-1 ? [1,0]
  : let(a=corner_p[i]-corner_p[i-1], b=corner_p[i+1]-corner_p[i]) unit(a*norm(b)/norm(a) + b*norm(a)/norm(b))];
corner_tab = curve(corner_p, corner_d, .5);
corner_u = [for (p=curve(corner_p, corner_d, facet_deg)) p[0]];
function dn(u) = half_w - lookup(u, corner_tab);             // distance back -> narrowing per side
// forehead: [depth of the dome, height where it starts]
function dome(end) = is_cab(end) ? [25,127] : [20,133];
brow = 5;                           // least drop of the dome, at the shoulders
function smin(a,b,k=3) = min(a,b) - pow(max(k-abs(a-b),0),2)/(4*k);   // the lesser, with a rounded change-over
function dz0(z,D) = smin(D[1], z-brow);                      // where the dome starts, under roof height z
function da(z,D)  = D[0]*(z-dz0(z,D))/(H-D[1]);              // and how far back it runs

// Points on the surfaces, and the directions along them
function F1(t,z) = let(y=t*(sidew(z)-face_n)) [y*y/bow, y, z];                              // face
function F2(u,z) = [u-8+pow(sidew(z)-face_n,2)/bow, sidew(z)-dn(u), z];                      // side
// roof: a runs over the dome from the face, 0 to 90 degrees; v is how far behind the end of the dome
function F3(a,v,i,D) = let(p=rp(i), z0=dz0(p[1],D), z=z0+(p[1]-z0)*sin(a), x=da(p[1],D)*(1-cos(a))+v, w=sidew(z), k=p[0]/w_sh)
  [x+pow(k*(w-face_n),2)/bow, k*(w-dn(x+8)), z];         // at the shoulder this is the side, F2
function nrm(a,b) = let(n=cross(a,b), m=n/norm(n)) m*[-.3,.6,.7] < 0 ? -m : m;
function ends(D,g,zb) = let(h=.05, zt=z_sh-brow, zz=concat([zb],[for (p=side_tab) if (p[0]<zt) p[0]],[zt]), nt=ceil(20/facet_deg), na=ceil(90/facet_deg)) concat(
  [for (t=[0:nt], z=zz)
    s(F1(t/nt,z)) + g*nrm(F1(t/nt+h,z)-F1(t/nt-h,z), F1(t/nt,z+h)-F1(t/nt,z-h))],
  [for (u=concat(corner_u,[36]), z=zz)
    s(F2(u,z)) + g*nrm(F2(u+h,z)-F2(max(8,u-h),z), F2(u,z+h)-F2(u,z-h))],
  [for (i=[0:nr], a=[0:na]) let(q=90*a/na)
    s(F3(q,0,i,D)) + g*nrm(F3(q+.5,0,i,D)-F3(max(0,q-.5),0,i,D), F3(q,0,i+1,D)-F3(q,0,i-1,D))],
  [for (i=[0:nr], u=concat(corner_u,[36])) let(v=u-8-da(rp(i)[1],D)) if (v>.2)
    s(F3(90,v,i,D)) + g*nrm(F3(90,v+h,i,D)-F3(90,v-h,i,D), F3(90,v,i+1,D)-F3(90,v,i-1,D))]);
module body(g=0, zb=z_sill) {
  P = [for (end=[0,1]) for (p=ends(dome(end),g,zb)) for (k=[-1,1])
        [end==0 ? s(antic)+p[0] : s(L-antic)-p[0], k*p[1], p[2]]];
  hull() polyhedron(P, [for (i=[0:3:len(P)-3]) [i,i+1,i+2]]);
}

// ================= Helpers =================
module rrect(w, h, r) offset(r) offset(-r) square([w,h], center=true);
// Child 2D shape (car-side view, mm) pushed through both walls / one wall
module both_sides() rotate([90,0,0]) linear_extrude(60, center=true) children();
module one_side(k) translate([0,k*15,0]) rotate([90,0,0]) linear_extrude(30, center=true) children();
// Child 2D shape (end view) pushed through the end wall. end 0 = cab end
module on_end(end, depth=8.6)
  translate([end==0 ? -2 : s(L)+2-depth, 0, 0]) rotate([90,0,90]) linear_extrude(depth) children();
module at_end(end) if (end==0) children(); else translate([s(L),0,0]) mirror([1,0,0]) children();
module ring(t) difference() { offset(t) children(); children(); }

// ================= 2D outlines =================
module door_2d() translate([0, s(z_floor+door_h/2)]) rrect(s(door_w), s(door_h), s(2.5));
module door_win_2d() for (k=[-1,1]) translate([k*s(12.3), s(100)]) rrect(s(14), s(33), s(3));
module win_2d() translate([0, s((win_z[0]+win_z[1])/2)]) rrect(s(win_w), s(win_z[1]-win_z[0]), s(4));
module cabwin_2d() translate([s(44), s(101.5)]) rrect(s(22), s(33), s(4));
module face_win_2d(k) scale([k,1]) offset(s(3)) offset(-s(3))
  polygon([[s(23),s(84)],[s(49),s(84)],[s(46.5),s(125)],[s(23),s(125)]]);
module storm_2d() translate([0,s(87.75)]) rrect(s(32), s(80.5), s(2.5));                    // cab end, flush
module storm_win_2d(end) translate([0, s(is_cab(end)?104:105)]) rrect(s(23.5), s(is_cab(end)?40:38), s(3));
module rdoor_2d() translate([0,s(88.7)]) rrect(s(32), s(82), s(2.5));                       // blind end, recessed
rdoor_in = s(10);                   // the blind-end door sits back 10" [P]
rdoor_t = .8;                       // thickness of that door, mm
module sides_open_2d() {
  for (d=doors) translate([s(d),0]) door_2d();
  for (w=wins)  translate([s(w),0]) win_2d();
  if (car=="A") cabwin_2d();
}

// ================= Shell =================
// Raised trim grows out of the wall in three steps of one layer each, from the Amfleet model: with a flat underside the whole first line of a rib
// hangs in the air, and on the first Amfleet some ribs came off. What grows is its children, moved down by .12 and .24 mm where they stand out less
module grow() for (j=[1:3]) intersection() {
  body(relief*j/3);
  for (d=j==3 ? [0] : [0,-.12*(3-j)]) translate([0,0,d]) children();
}
// Lines along the car, z in inches, .18 mm taller than line. In step j the underside is higher by .12 mm
module lines(z, x0, x1) for (j=[1:3]) intersection() {
  body(relief*j/3);
  for (v=z) translate([x0, -50, s(v)-line/2+.12*(j-2)]) cube([x1-x0, 100, line+.06-.12*(j-2)]);
}
module side_trim() {
  grow() both_sides() offset(line) sides_open_2d();                  // window and door frames; filled: the openings are cut later
  difference() {                                                     // rib groups, broken by the doors
    lines([45, 48.5, 52, 55.5, 70.5, 74, 77.5, 81], s(x_joint), s(L-x_joint));
    both_sides() for (d=doors) translate([s(d),0]) offset(s(1.5)) door_2d();
  }
  lines([z_drip], s(x_joint), s(L-x_joint));
  grow() both_sides()                                                // door guide-light housings
    for (x=concat([for (w=wins, k=[-1,1]) w+k*46], [doors[0]-61])) translate([s(x), s(117)]) square(s(4), center=true);
  // joint between fiberglass bonnet and stainless body, right over the roof
  intersection() {
    body(relief);
    for (x=[x_joint, L-x_joint]) translate([s(x)-line/2, -50, 0]) cube([line,100,100]);
  }
}
// door thresholds: these are what make the car 10 ft wide
module thresholds()
  for (d=doors, k=[-1,1]) translate([s(d), k*(s(sill_w)-.8), s(z_floor)-.4]) cube([s(door_w+5), 1.6, .8], center=true);
// Platform on the anticlimber: bowed front, three flanges, lower pads at the sides.
module step_2d(in=0) intersection() {
  translate([s(60)+in,0]) circle(s(60), $fn=240);
  translate([0,-s(24)+in]) square([s(20), s(48)-2*in]);
}
module platform(end) difference() {
  at_end(end) {
    z0 = z_coup+.1; z1 = s(z_floor); t = .5;                 // .25 mm higher than the apron, to clear the couplers
    translate([0,0,z0]) linear_extrude(z1-z0-.2) step_2d(.45);
    for (z=[z0, (z0+z1-t)/2]) translate([0,0,z]) linear_extrude(t) step_2d();
    translate([0,0,z1-t]) linear_extrude(t-.2) step_2d();
    translate([0,0,z1-t]) linear_extrude(t) intersection() { step_2d(); square([20,s(33)], center=true); }
  }
  body(-wall+.1, 20);
}
module end_trim(end) {
  cab = is_cab(end);
  grow() on_end(end) {                                               // frames, filled: the openings are cut later
    offset(line) storm_win_2d(end);
    if (!cab) offset(line) rdoor_2d();
    if (cab) for (k=[-1,1]) {
      offset(line) face_win_2d(k);
      for (y=[29.5,42]) translate([k*s(y),s(66.3)]) circle(d=s(10.5));
    }
    if (cab) translate([s(35.5), s(77.5)]) square([s(20), line], center=true);   // handrail over the lamps
  }
  // bonnet mouldings wrap round to the joint
  if (end==0) lines(belts, -1, s(x_joint)); else lines(belts, s(L-x_joint), s(L)+1);
  // spring and hose brackets on the corners; hinges and grab rails at the door
  intersection() {
    body(.5);
    union() {
      at_end(end) for (k=[-1,1], z=[52,70.5,93])
        translate([s(antic+12.5), k*s(57), s(z)]) cube([s(6), s(18), s(5)], center=true);
      if (cab) on_end(end) for (k=[-1,1]) {
        rail = k==1;                    // operator's side has the grab rail, the other the hinges
        for (z=rail ? [76,98] : [70.5,84,101]) translate([k*s(20),s(z)]) square([s(3),s(4)], center=true);
        if (rail) translate([k*s(20),s(87)]) square([line,s(22)], center=true);
      }
      else on_end(end) {                // blind end: grab rail at the viewer's left only, chain brackets [P]
        l = viewer_left(end);
        translate([l*s(20.2),s(85.8)]) square([line,s(17)], center=true);
        for (z=[77.3,94.3]) translate([l*s(19.2),s(z)]) square([s(2)+line,line], center=true);
        for (z=[71.5,100]) translate([l*s(19.8),s(z)]) square([s(3),s(3.5)], center=true);
        for (z=[75.3,87.5,99.5]) translate([-l*s(19.3),s(z)]) square([s(3),s(3.5)], center=true);
      }
    }
  }
  platform(end);
}
module end_cuts(end) {
  cab = is_cab(end);
  on_end(end) storm_win_2d(end);
  if (cab) {
    difference() { on_end(end) ring(line) storm_2d(); body(-.35, 20); }   // storm door outline
    on_end(end) face_win_2d(1);                                           // operator's window, open
    difference() { on_end(end) face_win_2d(-1); body(-.6, 20); }          // route sign: smooth, for a decal
    for (k=[-1,1], y=[29.5,42]) {       // lamps: lens seats plus a bore for fibre or an 0402 LED
      difference() { on_end(end) translate([k*s(y),s(66.3)]) circle(d=s(7.5)); body(-.35, 20); }
      on_end(end) translate([k*s(y),s(66.3)]) circle(d=1);
    }
  }
}
// raised centre of the apron, clears the coupler; and a little more height in its middle, where the couplers swing
module apron_cut(end) {
  at_end(end) translate([-2,-10.5,0]) cube([2+s(26),21,z_coup+.1]);
  on_end(end, 2+s(26)) polygon([[-s(47),0],[-s(47),s(35)],[-s(43.6),s(z_apron)],[s(43.6),s(z_apron)],[s(47),s(35)],[s(47),0]]);
}
// Blind-end storm door, set back behind its jambs
module back(end, d) translate([end==0 ? d : -d, 0, 0]) children();
module rear_door(end, window=true) difference() {
  intersection() {
    difference() { body(-.3); back(end, rdoor_in) body(-rdoor_t, 20); }
    on_end(end, 10) offset(.9) rdoor_2d();
    translate([-5,-50,s(z_floor)+.01]) cube([s(L)+10,100,100]);           // clear the chassis
  }
  difference() { on_end(end) rdoor_2d(); back(end, rdoor_in) body(0, 20); }
  if (window) {
    on_end(end, 10) storm_win_2d(end);
    difference() {                       // window seal: cut whole, as a ring would leave a zero-thickness fin against the window
      on_end(end, 10) offset(line) storm_win_2d(end); back(end, rdoor_in) body(-.3, 20);
    }
  }
}
// Floor of the recess, carried across to the screw blocks: they get supports, so it does not print in mid-air
module door_sills() for (n=[0,1]) if (!is_cab(n)) intersection() {
  body(-wall+.2, 20);
  at_end(n) translate([0,-9.1,s(z_floor)]) cube([6.6, 18.2, .5]);
}
// Upright pull handle on that door, by its viewer's left edge [P]
module door_pull(end) intersection() {
  back(end, rdoor_in) difference() { body(.5); body(-.2); }
  on_end(end) translate([viewer_left(end)*s(12.5), s(79)]) square([.5, s(6.5)], center=true);
}
// Air conditioning grilles: on the roof shoulders behind each bonnet, four per car
module grille(x, k) difference() {
  translate([s(x), k*s(37), s(140)]) cube([s(26),s(18),12], center=true);
  body(-.45, 20);
  intersection() {
    body(-.05, 20);
    for (i=[-3:3]) translate([s(x+i*3.5),k*s(37),s(140)]) cube([line,s(20),12], center=true);
  }
}
// Seats for the chassis and its screws, inside the shell
module mounts() {
  intersection() {                                           // ledges the chassis seats against
    difference() { body(-wall+.2, 20); body(-wall-.9, 20); }
    for (w=wins) translate([s(w), 0, s(z_floor)+.6]) cube([s(58), 60, 1.2], center=true);
  }
  intersection() {                                           // screw blocks inside each end
    body(-wall+.2, 20);
    for (x=[0, s(L)-13], y=[-30,9]) translate([x, y, s(z_floor)]) cube([13, 21, 3.5]);   // open behind the storm door
  }
  intersection() { body(-wall+.2, 20); mid_blocks(); }
  door_sills();
}
// Screw blocks inside two of the middle doors, against the twisting of the body. c: clearance round them
module mid_blocks(c=0) for (m=mid_scr) scale([1,sign(m[2]),1]) translate([s(doors[m[0]])-6-c, abs(m[2])-3.1-c, s(z_floor)-(c>0?1:0)]) cube([12+2*c, 20, 3.5+(c>0?1.5:0)]);
module at_mid() for (m=mid_scr) translate([s(doors[m[0]])+m[1], m[2], 0]) children();
module at_shell_screws() { for (x=[x_scr, s(L)-x_scr], k=[-1,1]) translate([x, k*11, 0]) children(); at_mid() children(); }
module screw_holes() at_shell_screws() translate([0,0,s(z_floor)-e]) cylinder(d=screw_pilot, h=5);

module grilles() for (x=[x_joint+15.5, L-x_joint-15.5], k=[-1,1]) grille(x, k);

// Plain shell for printed paper sides and front (paper/decals.py): same envelope and mounts.
// Sides and cab front are smooth and closed, with only the end platforms and door thresholds;
// the surfaces that get no paper keep their roof grilles and recessed blind-end doors.
module paper_shell() difference() {
  union() {
    difference() {
      union() { body(); thresholds(); for (n=[0,1]) platform(n); }
      body(-wall, 20);
      for (n=[0,1]) { apron_cut(n); if (!is_cab(n)) on_end(n) rdoor_2d(); }
      grilles();
    }
    for (n=[0,1]) if (!is_cab(n)) rear_door(n, window=false);          // smooth, for a decal
    mounts();
  }
  screw_holes();
}
// The detailed shell without its ceiling; shell() below adds that.
module shell_body() difference() {
  union() {
    difference() {
      union() { body(); side_trim(); thresholds(); for (n=[0,1]) end_trim(n); }
      body(-wall, 20);                                       // hollow
      both_sides() sides_open_2d();                          // doors and windows
      for (n=[0,1]) { end_cuts(n); apron_cut(n); if (!is_cab(n)) on_end(n) rdoor_2d(); }
      grilles();
    }
    for (n=[0,1]) if (!is_cab(n)) { rear_door(n); door_pull(n); }
    // recessed door leaves
    difference() {
      intersection() { body(-.6); both_sides() for (d=doors) translate([s(d),0]) offset(.15) door_2d(); }
      body(-.6-wall, 20);
      intersection() { body(-wall, 20); translate([0,-50,0]) cube([s(L),100,s(z_floor)+.01]); } // clear the chassis
      both_sides() for (d=doors) translate([s(d),0]) door_win_2d();
      difference() {                                         // meeting line of the leaves
        both_sides() for (d=doors) translate([s(d)-line/2, s(z_floor)]) square([line, s(door_h)]);
        body(-.95, 20);
      }
    }
    // Side windows: a bar across, except the destination sign window, which has a
    // solid sign box behind the top of the glass. Signs are diagonally opposite:
    // nearest the cab on one side (y<0), farthest on the other.
    for (k=[-1,1], i=[0:2]) let(sign = i==(k<0?0:2)) intersection() {
      difference() { body(sign ? -.55 : -.2); body(-wall, 20); }
      one_side(k) translate([s(wins[i]), 0]) intersection() {
        offset(.1) win_2d();
        translate([-20, sign ? s(104.5) : s(z_bar)-.35]) square([40, sign ? 20 : .7]);
      }
    }
    mounts();
  }
  screw_holes();
}

module side_of(front, x) translate([front ? x-500 : x, -50, -50]) cube([500,100,150]);
// halves of the shell passed as child
module shell_front() union() {
  intersection() { children(); side_of(true, s(x_split)); }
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
module shell_rear() intersection() { children(); side_of(false, s(x_split)); }

// ================= Chassis =================
// Underfloor equipment, placed from photographs: positions are good to about 10 in. What each box
// is, and how sure that is: docs/chassis_labels.pdf and RESEARCH.md. Both car types share it.
// k: side, 1 = right facing forward (y>0), -1 = left. x0, x1, y0, y1, zb in inches; zb is the bottom.
z_cbi = s_in(z_cb);
module ebox(k, x0, x1, y0, y1, z0, z1=z_cbi+.5) scale([1,k,1]) translate([s(x0),s(y0),s(z0)]) cube([s(x1-x0),s(y1-y0),s(z1-z0)]);
// Cabinet with n raised door panels; latch adds clips along the bottom edge
module cabinet(k, x0, x1, zb, y0=22, y1=49, n=1, latch=false) {
  ebox(k, x0, x1, y0, y1, zb);
  w = (x1-x0-1.5)/n;
  for (i=[0:n-1]) ebox(k, x0+1.5+i*w, x0+i*w+w, y1-1, y1+1.1, zb+1.8, 36.5);
  if (latch) for (i=[1:3]) ebox(k, x0+i*(x1-x0)/4-1, x0+i*(x1-x0)/4+1, y1, y1+2, zb+1, zb+5);
}
// Bank of open resistor grids: rail on top, two rows of insulators in three groups
module grids(k, x0, x1, zb=16) {
  ebox(k, x0, x1, 24, 45.5, zb+1);
  for (x=[x0, x1-2]) ebox(k, x, x+2, 24, 49, zb);
  ebox(k, x0-1.5, x1+1.5, 40, 51, 31.8, 34.2);
  g = (x1-x0-4)/3;
  for (z=[zb+3, zb+9.5], i=[0:2], j=[0:2]) ebox(k, x0+2+(i+.5)*g+(j-1)*4.7-1.5, x0+2+(i+.5)*g+(j-1)*4.7+1.5, 45, 48.5, z, z+4);
}
// Horizontal tank with domed ends, joined to the floor
module tank(k, x0, x1, y, z, r, strap=0) scale([1,k,1]) translate([0,s(y),s(z)]) {
  hull() { translate([s(x0+r*.4),0,0]) rotate([0,90,0]) cylinder(r=s(r), h=s(x1-x0-r*.8)); 
           translate([s(x0),0,0]) rotate([0,90,0]) cylinder(r=s(r*.6), h=s(x1-x0)); }
  translate([s(x0+r*.4),-s(r*.95),0]) cube([s(x1-x0-r*.8), s(r*1.9), z_cb-s(z)+.2]);
  if (strap>0) for (i=[1:strap]) translate([s(x0+i*(x1-x0)/(strap+1))-.3,0,0]) rotate([0,90,0]) cylinder(r=s(r)+.3, h=.6);
}
module equipment() {
  // left side, front to rear
  cabinet(-1, 300, 320, 23, y1=46);
  tank   (-1, 325, 400, 42, 36, 8, 2);                      // air reservoir
  grids  (-1, 405, 462);  grids(-1, 477, 534);
  cabinet(-1, 556, 612, 14, n=3);
  cabinet(-1, 629, 654, 13, latch=true);
  cabinet(-1, 656, 671, 13, y1=47);
  tank   (-1, 675, 692, 42, 29, 6);
  // right side, front to rear
  cabinet( 1, 210, 239, 16);
  cabinet( 1, 263, 288, 15, n=2);
  ebox   ( 1, 297, 305, 30, 46, 24);  tank(1, 306, 322, 41, 30, 5);
  cabinet( 1, 340, 357, 25, y1=46);
  cabinet( 1, 369, 392, 24);  ebox(1, 377, 385, 36, 46, 16);     // red box and the stub below it
  grids  ( 1, 403, 460);  grids(1, 475, 532);
  cabinet( 1, 592, 633, 15, n=2);
}
module chassis() {
  difference() {
    union() {
      intersection() { body(-wall-clr, 20); translate([-1,-50,z_cb]) cube([s(L)+2,100,floor_t]); }
      for (t=trucks) translate([s(t),0,7]) cylinder(d=7, h=z_cb-7+.2);
      equipment();
      at_shell_screws() translate([0,0,s(z_floor)-screw_grip]) cylinder(d=6.2, h=screw_grip-.5);   // pads under the shell screws; 7 would touch the shell
      ebox(1, 216, 656, -7, 7, 28);                           // centre spine: not on the real car, stiffens the floor
    }
    for (t=trucks) {
      translate([s(t),0,7]) cylinder(d=screw_pilot, h=8);
      for (k=[-1,1]) translate([s(t+k*wheelb/2),0,z_cb]) cube([14,23,2], center=true); // wheel wells
    }
    at_shell_screws() translate([0,0,z_cb-2]) cylinder(d=screw_clear, h=5);
    at_mid() translate([0,0,-1]) cylinder(d=screw_head, h=1+s(z_floor)-screw_grip);                 // way in for the head and the screwdriver
    // coupler seats, as wide as the detachable couplers swing, and their screws. The pads of the shell screws beside them stay whole
    for (n=[0,1]) at_end(n) {
      difference() { translate([-14,-10.5,z_cb-1]) cube([28,21,z_coup-z_cb+1]); for (k=[-1,1]) translate([x_scr,k*11,0]) cylinder(d=6.2, h=20); }
      translate([x_pin,0,z_cb-1]) cylinder(d=screw_pilot, h=5);
    }
  }
}
// Halves joined by a half-lap at mid-car: glue, or two M2 screws
xl = 250 + s_in(6);                  // screw line; the cut starts at 250, in a gap in the equipment
module lap_cut(front) {
  x0 = s(xl)-6; zm = z_cb + floor_t/2;
  if (front) { side_of(false, x0+12); translate([x0,-50,-50]) cube([13,100,50+zm+.05]); }
  else       { side_of(true, x0);     translate([x0-1,-50,zm-.05]) cube([13,100,50]); }
}
module chassis_half(front) difference() {
  chassis(); lap_cut(front);
  for (k=[-1,1]) translate([s(xl), k*3.8, z_cb-8]) cylinder(d=front?screw_pilot:screw_clear, h=20);
}

// ================= Interior =================
// Drop-in tray: seats, windscreens, cab and bulkhead on a thin floor. It sits on the chassis
// and the shell goes over it. The shell's screw blocks come down past the ends, so whatever
// stands above them is a separate corner piece, glued on top of its block.
// Nothing is thinner than 0.3 mm. The 0.4 mm nozzle prints that with Arachne walls.
// Seat layout [N]: NYCT Operations Planning; No. 2 end from a photo of car 5617. A car 70 seats, B car 76 [D].
// Heights h are inches above the floor; d is inches in from the outside of the tray.
yw   = 14.4;                         // half width of the tray, mm: clears the shell's ledges and collar
i_fl = .5;                           // floor, mm
seat_w = 17;  seat_div = .3;         // seat pitch, inches; raised divider, mm
scr  = .5;                           // windscreen thickness, mm
pair_w = 35;                         // crosswise pair, tray edge to aisle, inches
x_blk = door1-25-scr*scale_ratio/25.4-2*seat_w;             // cab bulkhead, passenger side
module at_floor(x=0) translate([s(x), 0, s(z_floor)]) children();
module sides(k) scale([1,k,1]) children();
// Seat in section, depth out from the back. The 45 degree underside prints without supports.
function seat_p(r) = [[0,0],[0,33],[4.2-r,33],[6.4-r,17.6-r],[20.5,18-r],[21.5,17-r],[21.5,14.5],[7,0]] * s(1);
module seats(n, w) {
  linear_extrude(s(w)) polygon(seat_p(.8));
  for (i=[0:n]) translate([0,0,i*(s(w)-seat_div)/n]) linear_extrude(seat_div) polygon(seat_p(0));
}
module bench(x, n, k, w=seat_w) at_floor(x) sides(k) translate([0,yw,0]) rotate([90,0,90]) scale([-1,1,1]) seats(n, n*w);
module pair(x, dir, k) at_floor(x) sides(k) translate([0,yw,0]) rotate([90,0,0]) scale([dir,1,1]) seats(2, pair_w);
module windscreen(x, k) at_floor() sides(k) translate([s(x)-scr/2, yw, 0]) rotate([90,0,90]) linear_extrude(scr)
  scale([-1,1]) polygon([[0,0],[9,0],[22,13],[22,45],[20.5,46.5],[0,46.5]] * s(1));
module lining(x0, x1) at_floor(x0) for (k=[-1,1]) sides(k) translate([0,yw-.6,0]) cube([s(x1-x0), .6, s(36)]);
// Cab [M]: from videos of cars 6088, 6192 and 6252 (see RESEARCH.md), sized against the doors and windows.
// Facing forward, y>0 is on the right. (x, height) profiles run across the car from y0 to y1.
module across(y0, y1) at_floor() translate([0,s(y1),0]) rotate([90,0,0]) linear_extrude(s(y1-y0)) children();
module box(x, y, z) at_floor() translate([s(x[0]),s(y[0]),s(z[0])]) cube([s(x[1]-x[0]),s(y[1]-y[0]),s(z[1]-z[0])]);
// Controls on the console: y across, d inches down its upper or lower slope
module on_upper(y, d) at_floor() translate([s(23+d*.707), s(y), s(38-d*.707)]) rotate([0,45,0]) children();
module on_lower(y, d) at_floor() translate([s(27+d*.966), s(y), s(34-d*.258)]) rotate([0,14.9,0]) children();
module knob(d=.4, h=.2) translate([0,0,-.1]) cylinder(d=d, h=h+.1, $fn=16);
module bulkhead() {
  bx = x_blk-2.3;                                            // face on the cab side
  intersection() {
    body(-wall-.3, 20);
    difference() {
      union() {
        at_floor(bx) translate([0,-15.1,0]) cube([s(2.3), 30.2, 40]);
        at_floor(bx) rotate([90,0,90]) {
          translate([0,0,-.25]) linear_extrude(s(2.3)+.5)    // door frame, both sides
            intersection() { ring(.3) translate([0,s(37.5)]) rrect(s(32), s(79), .1); translate([-20,0]) square(40); }
          linear_extrude(s(2.3)+.25) {                       // passenger side
            for (k=[-1,1]) translate([k*s(33.2),s(49.3)]) ring(.35) rrect(s(27.5), s(31.5), .1); // ad frames
            translate([0,s(53)]) ring(.35) rrect(s(22), s(30), s(4));                            // window frame
            translate([s(13),s(30.5)]) square([s(3.5),s(10)], center=true);                      // latch
            translate([s(22),s(72.5)]) square([s(8.5),s(3.2)], center=true);                     // car number
          }
        }
      }
      at_floor(bx) rotate([90,0,90]) translate([0,s(53),-1]) linear_extrude(4) rrect(s(22), s(30), s(4));
    }
  }
}
// Console and sign compartment, at the front wall. The shell's screw blocks take up the corners, so
// these become corner pieces, with feet on the tray between the blocks.
module cab_front() intersection() {
  body(-wall-.5, 20);
  union() {
    // console: a pedestal at the left, a deeper box under the controller at the right
    across(17.5, 31.5) polygon([[20,0],[33,0],[33,17],[42,26],[42,30],[27,34],[23,38],[20,38]] * s(1));
    across(31, 52)     polygon([[20,0],[37,0],[37,21],[42,26],[42,30],[27,34],[23,38],[20,38]] * s(1));
    for (y=[20,22.5,25.5,28.5]) on_upper(y, 1.4) knob();
    for (y=[20.5,23,25.5,28,30.5]) on_upper(y, 4.1) knob();
    for (p=[[26,2],[29.5,2.5],[20.5,5.5],[23.5,5],[26.5,5.2],[22,8.6],[24.7,8.3],[27.3,8],[30.3,8.6],[22,11.7]]) on_lower(p[0], p[1]) knob();
    for (y=[25,28.6]) on_lower(y, 11.7) translate([0,0,.05]) cube([.7,.7,.3], center=true);
    on_upper(34.8, 2.7) knob(s(4), .25);                                   // air gauge
    for (y=[39.5,42]) on_upper(y, 1.8) knob();
    box([28.5,40.5], [33.7,45.7], [28,37.5]);                              // master controller
    at_floor() translate([s(33),s(41.5),s(37)]) cylinder(d=s(5.2), h=s(3.5));
    // its crank handle, solid down to the console so that nothing hangs in the air
    hull() for (p=[[33,41.5,40.5],[31.5,46.5,43.5]]) at_floor() translate([s(p[0]),s(p[1]),s(30)]) cylinder(d=.5, h=s(p[2]-30), $fn=16);
    at_floor() translate([s(31.5),s(46.5),s(30)]) cylinder(d=.8, h=s(14.5), $fn=16);
    for (y=[23.5,34]) box([20,23], [y,y+3], [37,42]);                      // signal lights, and the
    box([20,23], [28,32.5], [37,43]);                                      // speedometer between them
    // sign compartment: a flat panel, with the hand brake lever lying across it
    difference() {
      box([20,25], [-50,-17], [0,78]);
      for (z=[33,42]) box([24.3,26], [-46,-16], [z-.45,z+.45]);
    }
    hull() for (p=[[-25,34.5],[-43,38.7]]) box([24.5,26.8], [p[0]-.8,p[0]+.8], [p[1]-1.6,p[1]+1.6]);
  }
}
module hand_brake() {
  box([26.8,35.8], [-27,-18], [0,1.9]);
  box([28.5,33.5], [-24.7,-20.3], [0,32]);
  at_floor() translate([s(31),s(-20.3),s(32)]) rotate([90,0,0]) cylinder(d=s(5.8), h=s(4.4));
  box([28.8,33], [-20.4,-18], [10,33]);                      // chain housing
}
module cab() {
  bulkhead(); cab_front();
  // the rest is open floor, the full width of the car
  at_floor() translate([s(61), s(35), 0]) {                  // operator's seat
    cylinder(d=s(9), h=s(5)); cylinder(d1=s(5), d2=s(14), h=s(16.2));
    translate([-s(8),-s(8.5),s(16)]) cube([s(16),s(17),s(3.5)]);
    translate([s(5.5),-s(8.5),s(16)]) cube([s(2.5),s(17),s(18)]);
  }
}
x_end = 13.25; h_blk = 3.5;           // reach of the shell's screw blocks from each end, and their height, mm
module end_zone(n, x=x_end) translate([n==0 ? -5 : s(L)-x, -50, 0]) cube([x+5, 100, 100]);
// clearance round the screw blocks and the recessed doors, holes over the coupler screws
module interior_cuts() { mid_blocks(.25); at_floor() {
  for (n=[0,1], k=[-1,1]) translate([n==0?-1:s(L)-x_end, k>0?8.75:-28.75, -1]) cube([x_end+1, 20, 5]);
  for (n=[0,1]) if (!is_cab(n)) translate([n==0?-1:s(L)-7.1, -9, -1]) cube([8.1, 18, 5]);
  for (x=[x_pin, s(L)-x_pin]) translate([x,0,-1]) cylinder(d=2.6, h=3);
  for (p=poles) translate([s(p[0]),s(p[1]),-1]) cylinder(d=.65, h=3);   // stanchions: 0.5 mm wire
} }
// Everything that stands on the floor, before it is divided into tray and corner pieces
module furniture() {
  e0 = 25; e1 = 25+scr*scale_ratio/25.4;                      // door edge; far face of the windscreen
  if (car=="A") cab();
  intersection() {
    body(-wall-1.25, 20);
    union() {
      for (i=[0:3], k=[-1,1]) { windscreen(doors[i]-(e0+e1)/2, k); windscreen(doors[i]+(e0+e1)/2, k); }
      lining(car=="A" ? s_in(x_end) : 20, doors[0]-e0); lining(doors[3]+e0, L-20);
      for (i=[0:2]) lining(doors[i]+e0, doors[i+1]-e0);
      for (i=[0:2], k=[-1,1]) {                               // each bay: 3 along the side, 2+2 back to back, 3
        bench(doors[i]+e1, 3, k); bench(doors[i+1]-e1-3*seat_w, 3, k);
        for (dir=[-1,1]) pair(wins[i], dir, k);
      }
      for (k=[-1,1]) {
        bench(doors[3]+e1, 3, k, 15.4);                      // No. 2 end: 3 along each wall. The third is a corner
                                                             // piece; narrow, so that the cut falls beside a divider
        if (car=="A") bench(x_blk, 2, k);
        else { bench(doors[0]-e1-3*seat_w, 3, k); pair(23.5, 1, k); }
      }
    }
  }
}
module tray() difference() {
  union() {
    difference() { furniture(); for (n=[0,1]) end_zone(n); }
    intersection() {
      body(-wall-.3, 20);
      at_floor() {
        translate([0,-yw,0]) cube([s(L), 2*yw, i_fl]);
      }
    }
    if (car=="A") {
      hand_brake();
      intersection() { cab_front(); at_floor() translate([0,-8.7,0]) cube([x_end, 17.4, h_blk-.05]); }  // feet of the cab front
    }
  }
  interior_cuts();
}
// Corner piece at end n, side k, in place on its screw block
module corner(n, k) intersection() {
  furniture(); end_zone(n, x_end-.1);
  translate([-10, k>0 ? 0 : -50, s(z_floor)+h_blk+.05]) cube([s(L)+20, 50, 100]);
}
// the four corner pieces of one car, flat on the bed and close together: a part of their own, so that the tray stays narrow
module seats_plate() for (n=[0,1], k=[-1,1])
  translate([n==0 ? -11 : 5-s(L)+x_end, -k*2.2, -h_blk-.05]) corner(n, k);
module interior() { tray(); for (n=[0,1], k=[-1,1]) corner(n, k); }

// ================= Truck =================
// Buckeye cast frame, from photographs of frames 19325 and 20302, for pinpoint wheelsets.
// Origin: pivot at rail level. +x is the inboard end, with the long horn: it faces mid-car.
module frame2d() {                             // inches: x from the pivot, z above rail
  w = wheelb/2;
  scale(s(1)) offset(-1) offset(1) {
    polygon([[-57,27.5],[-57,31.5],[-52,32.3],[50,32.3],[65,24],[65,19.5],[53,26.5],[-50,26.5]]);     // top rail and horns
    for (k=[-1,1]) scale([k,1]) {
      polygon([[19,27],[w-11,13],[w-8,10.5],[w+7.5,10.5],[w+10.5,15],[w+10.5,27]]);                   // pedestals
      translate([0,11]) square([w,5]);                                                                // lower member
    }
    translate([-12,11]) square([24,18]);                                                              // bolster end
  }
}
// clip: bearings inside the wheels for a printed axle to snap into, from below, instead of cups in the sideframes for pointed ones
module truck(clip=false) {
  za = wheel_d/2; w = wheelb/2; wb = s(wheelb); yi = axle_len/2 - 1.0; ft = 2.5; yo = yi+ft;
  module out(x0,x1,z0,z1,d,y=yo) translate([s(x0),y-.3,s(z0)]) cube([s(x1-x0),d+.3,s(z1-z0)]);      // block standing d proud of the frame
  difference() {
    union() {
      for (k=[-1,1]) scale([1,k,1]) {
        difference() {
          translate([0,yo,0]) rotate([90,0,0]) linear_extrude(ft) frame2d();
          for (i=[-1,1]) translate([s(i*w),yo-.45,0]) rotate([-90,0,0]) linear_extrude(1) difference() {   // arch over the journal box
            translate([-s(8.6),-s(27.6)]) square([s(17.2),s(20)]);
            translate([-s(7),-s(26)]) square([s(14),s(20)]);
          }
          translate([-s(12),yo-.8,s(16)]) cube([s(24),1,s(10.5)]);                                    // bolster end sits back
        }
        for (i=[-1,1]) {
          out(i*w-6.5, i*w+6.5, 9.5, 24.5, .5);                                                       // journal box
          translate([s(i*w), yo+.4, za]) rotate([-90,0,0]) difference() { cylinder(d=3.2, h=.6); translate([0,0,.25]) cylinder(d=2.2, h=1); }
          translate([s(i*19), yi+ft/2, s(15.5)]) for (j=[0:3]) translate([0,0,j*s(2.9)]) {            // coil springs
            cylinder(d=2.3, h=s(2.9)+.02); translate([0,0,s(.7)]) cylinder(d=3.1, h=s(1.5)); }
          out(i*28-4, i*28+4, 8.5, 15.5, 1.1);                                                        // shoe beam hangers and bolts
          for (z=[10.3,13.7]) translate([s(i*28), yo+1, s(z)]) rotate([-90,0,0]) cylinder(d=.8, h=.5);
        }
        out(-28, 28, 9.5, 13.5, 1.1);                                                                 // third-rail shoe beam
        out(3, 17, 9, 18, 1.5);  out(5, 15, 8.5, 11.5, 2.6);                                          // shoe holder and shoe
        out(-50, 49, 28.6, 30.4, .35);                                                                // conduit
      }
      if (clip) clip_frame(yi);
      else {
      translate([-3.5, -yi-.5, za-1.2]) cube([7, 2*yi+1, 7-za+1.2]);                                  // bolster
      translate([-4, -5, za-1.2]) cube([8, 10, 7-za+1.2]);
      for (a=[0,180]) rotate(a) translate([3.4,-6.2,0]) hull() {                                      // traction motors
        translate([0,0,3.6]) cube([6.2,8.4,2.6]); translate([1,.4,2.8]) cube([4.2,7.6,4]); }
      }
    }
    if (!clip) for (i=[-1,1], k=[-1,1]) translate([i*wb/2, k*(yi-e), za])                         // bearing cups
      rotate([-90*k,0,0]) cylinder(d1=2.3, d2=.3, h=1.12);
    translate([0,0,-1]) cylinder(d=screw_clear, h=clip ? 8-.25 : 20);                 // clip: a thin skin stays over the hole, so that the plate bridges cleanly. The screw goes through it
    translate([0,0,-1]) cylinder(d=screw_head, h=1+za+.7);
  }
}
// ---- Clip-in running gear, from the LIRR M3 model: github.com/jsoltren/lirr_mnr_m3 ----
// The bearings, axles and wheels are copied from it, so that wheelsets can be swapped between the two.
journal_d = 3.6;                     // what turns in the truck
wheel_gap = 14.4;                    // between the backs of the wheels
clip_y    = 6.45;                    // outside of the bearing plates, mm from the center line
z_top     = s(32.3);                 // top of the sideframes. The inner frame is as high, so upside down it all stands on the bed
// Two plates between the wheels, tied together round a well for the pivot, by the bolster and at the ends
module clip_frame(yi) {
  za = wheel_d/2;  xa = s(wheelb)/2;  rb = journal_d/2+.15;  m = (journal_d-clip_grip)/2;
  fl = sqrt(rb*rb-m*m)+.25;                                                          // the narrowest part of the mouth is .25 high: two or three layers
  for (k=[-1,1]) translate([0,k>0 ? clip_y : 2.2-clip_y,0]) rotate([90,0,0]) linear_extrude(2.2) difference() {
    for (i=[-1,1]) scale([i,1]) offset(-.5) offset(.5) polygon([[-.1,z_top],[xa+3.1,z_top],[xa+3.6,z_top-.5],[xa+3.6,2.9],[xa-3.6,2.9],[xa-3.6,6.7],[xa-4.1,7.2],[6.4,7.2],[4.9,5.1],[-.1,5.1]]);
    for (i=[-1,1]) translate([i*xa,0]) {
      translate([0,za]) circle(r=rb);
      polygon([[-m,za],[-m,za-fl],[-rb*1.12,2.8],[rb*1.12,2.8],[m,za-fl],[m,za]]);
    }
  }
  translate([-4.6,-4.4,za-1.2]) cube([9.2,8.8,7-za+1.2]);                             // center plate, at the bottom of the well
  for (k=[-1,1]) scale([1,k,1]) translate([-3.5,4.3,za-1.2]) cube([7,yi+.5-4.3,z_top-za+1.2]);   // bolster
  for (i=[-1,1]) scale([i,1,1]) {
    translate([4.5,-4.4,7.2]) cube([4.9,8.8,z_top-7.2]);
    hull() { translate([4.4,-3.7,3.6]) cube([5,7.4,4]); translate([5.2,-3.3,2.8]) cube([3.4,6.6,4]); }                     // traction motor, clear of the clips
    translate([xa+2.8,-clip_y+.1,5.6]) cube([.8,2*clip_y-.2,z_top-.5-5.6]);            // end cross member
  }
}
// Wheel to glue: dished plate and hub. The recess grips the axle along three lines, and is a little wider between them: room for glue and air.
// joined: without the recess, as when glued up
socket = 2.1;  lobe = .1;            // depth of the recess, which leaves .5 behind it; and how much wider it is between the lines
module solid_wheel(joined=false) difference() {
  union() {
    difference() {
      wheel_body();
      translate([0,0,1.9]) difference() { cylinder(d1=wheel_d-2.6, d2=wheel_d-1.4, h=.8); translate([0,0,-1]) cylinder(d=4.8, h=3); }
    }
    cylinder(d=2.4, h=2.9);
  }
  if (!joined) {
    translate([0,0,-1]) linear_extrude(1+socket) polygon([for (a=[0:3:357]) ((journal_d+axle_fit)/2 + lobe*(1-cos(3*a))/2)*[cos(a),sin(a)]]);
    translate([0,0,-e]) cylinder(d1=journal_d+.95, d2=journal_d+.25, h=.35);           // against the squashed first layer
  }
}
// Its axle goes down to the bottom of both recesses, which sets the gauge. The dimples hold glue and clear a sagging recess
module solid_axle() difference() {
  l = wheel_gap+2*socket;
  union() { cylinder(d1=journal_d-.6, d2=journal_d, h=.3); translate([0,0,.3]) cylinder(d=journal_d, h=l-.6); translate([0,0,l-.3]) cylinder(d1=journal_d, d2=journal_d-.6, h=.3); }
  for (z=[-1,l-.3]) translate([0,0,z]) cylinder(d=1.8, h=1.3);
}
// Wheel and axle to screw together. The axle butts against the backs of the wheels, which sets the gauge, and an M2 x 6 pan head screw
// goes in through each wheel
module hollow_wheel() difference() {
  union() {
    difference() { wheel_body(); translate([0,0,2.6-max(.5,head_sink)]) cylinder(d=wheel_d-1.6, h=2); }
    cylinder(d=journal_d, h=2.6-head_sink);
  }
  translate([0,0,-1]) cylinder(d=1.8, h=9);
}
module hollow_axle() difference() { cylinder(d=journal_d, h=wheel_gap); translate([0,0,-1]) cylinder(d=2, h=wheel_gap+2); }
// For one truck: 4 wheels and 2 axles
module wheel_plate(gap, y) { for (i=[0,1], j=[0,1]) translate([i*13, j*13, 0]) children(0); for (i=[0,1]) translate([26+i*gap, y, 0]) children(1); }
// Put together; the hollow one with the heads of its screws, 5 mm across and up to 1.7 high
module clip_wheelset(hollow=true) rotate([90,0,0]) {
  cylinder(d=is_undef($jd) ? journal_d : $jd, h=wheel_gap+(hollow ? 0 : 1), center=true);
  for (k=[0,1]) mirror([0,0,k]) translate([0,0,wheel_gap/2]) if (hollow) { hollow_wheel(); translate([0,0,.5]) cylinder(d=1.9, h=1); translate([0,0,2.6-head_sink-e]) cylinder(d=5, h=1.7+e); }
    else solid_wheel(joined=true);
}
module wheelset() rotate([90,0,0]) {          // display only: buy metal ones
  cylinder(d=1.6, h=axle_len-2, center=true);
  for (k=[-1,1]) translate([0,0,k*7.2]) scale([1,1,k]) wheel_body();
}
// Wheel, back face at z=0, flange first
module wheel_body($fn=128) {
  cylinder(d1=wheel_d+.9, d2=wheel_d+1.4, h=.3);
  translate([0,0,.3]) cylinder(d=wheel_d+1.4, h=.3);
  translate([0,0,.6]) cylinder(d1=wheel_d+1.2, d2=wheel_d, h=.3);
  cylinder(d=wheel_d, h=2.6);
}
// Printable display wheels for one truck: 4 wheels and 2 gauge sleeves, on axles of 0.041" lock wire
module wheels() {
  for (i=[0,1], j=[0,1]) translate([i*13, j*13, 0]) difference() {
    union() { wheel_body(); cylinder(d=3.6, h=2.6+hub_out); }
    translate([0,0,-1]) cylinder(d=rod_d+.05, h=5+hub_out);
    translate([0,0,2.1]) difference() { cylinder(d=wheel_d-1.6, h=1); cylinder(d=3.6, h=1); }
  }
  for (i=[0,1]) translate([26+i*6, 6, 0]) difference() {
    cylinder(d=3.6, h=14.4);
    translate([0,0,-1]) cylinder(d=rod_d+.25, h=17);
  }
}

// ================= Ceiling =================
// Section measured from a photo looking straight down the car, layout from a video of car 5981 (see
// RESEARCH.md): a high flat ceiling, sloped advertisement coves
// down both sides, and a lower plain ceiling at each end, from just before the end door.
// zm: main ceiling, zd: lower ends, yk: where the cove starts, inches; g: slope of the cove.
cx = [doors[0]+34.5, doors[3]-34.5];                         // the drop at each end
module along(x0, x1) translate([s(x0),0,0]) rotate([90,0,90]) linear_extrude(s(x1-x0)) scale(s(1)) children();
module above(zm, zd, yk, g, up=0) {                          // everything over the ceiling, raised by up
  module sect(z) polygon([[-70,170],[-70,zm+up-g*(70-yk)],[-yk-(zm-z)/g,z+up],[yk+(zm-z)/g,z+up],[70,zm+up-g*(70-yk)],[70,170]]);
  along(-10, L+10) intersection() { sect(zd); sect(zm); }
  for (r=[[-10,cx[0]],[cx[1],L+10]]) along(r[0], r[1]) sect(zd);
}
module blk_slot(c) if (car=="A") translate([s(x_blk-2.3)-.25-c, -50, s(100)]) cube([s(2.3)+.5+2*c, 100, 50]);   // for the cab bulkhead
// Seams between the advertisement panels
module cove_seams(zm, zd, yk, g, d) difference() {
  for (i=[0:12]) let(x=cx[0]+i*(cx[1]-cx[0])/12) for (k=[-1,1]) translate([s(x)-line/2, k*s(50)-s(10.5), s(100)]) cube([line, s(21), 50]);
  above(zm, zd, yk, g, s_in(d));
}

// Built into the shell: solid from the ceiling up to the roof. The coves carry a flat bridge, so the
// roof needs no supports; the bridged part is plain.
module ceiling_fill() difference() {
  intersection() { body(-wall+.2, 20); above(135, 130, 39, .8); }
  cove_seams(135, 130, 39, .8, .25);   // no groove along the lamps: it would need supports
  blk_slot(.3);
}
// Under-side of the chassis ledges at 45 degrees, so that they need no supports either
module ledge_wedge() for (w=wins, k=[-1,1]) scale([1,k,1]) translate([s(w-31),0,s(z_floor)]) rotate([90,0,90])
  linear_extrude(s(62)) polygon([[15.41,-.01],[10,-.01],[10,5.4]]);
module shell() { difference() { shell_body(); ledge_wedge(); } ceiling_fill(); }

// Halves for shells with a solid ceiling: the collar stops below it (top, inches), and its free end slopes up
module closed_front(top=124) union() {
  intersection() { children(); side_of(true, s(x_split)); }
  difference() {
    intersection() {
      difference() {
        union() {
          intersection() { body(-wall+.2, 20); side_of(true, s(x_split)); }
          body(-wall-.12, 20);
        }
        body(-wall-1.1, 20);
      }
      translate([s(x_split)-5, -50, s(z_floor)+.3]) cube([10, 100, s(top-z_floor)]);
    }
    translate([s(x_split),50,s(z_floor)]) rotate([90,0,0]) linear_extrude(100) polygon([[0,0],[6,0],[6,6]]);
  }
}

// ================= Shells with closed windows =================
// The same outside, with panes set back in the window openings. Hollow, or solid above the floor, to
// print with sparse infill and no supports. Both take the usual chassis.
module closed_body(bores=true) {
  difference() {
    union() { body(); side_trim(); thresholds(); for (n=[0,1]) end_trim(n); }
    difference() { both_sides() { for (w=wins) translate([s(w),0]) win_2d(); if (car=="A") cabwin_2d(); } body(-.8, 20); }
    difference() { both_sides() for (d=doors) translate([s(d),0]) door_2d(); body(-.6, 20); }
    difference() { both_sides() for (d=doors) translate([s(d),0]) door_win_2d(); body(-1, 20); }
    difference() { both_sides() for (d=doors) translate([s(d)-line/2, s(z_floor)]) square([line, s(door_h)]); body(-.95, 20); }
    for (n=[0,1]) if (is_cab(n)) {
      difference() { on_end(n) ring(line) storm_2d(); body(-.35, 20); }
      difference() { on_end(n) storm_win_2d(n); body(-.8, 20); }
      difference() { on_end(n) for (k=[-1,1]) face_win_2d(k); body(-.6, 20); }
      for (k=[-1,1], y=[29.5,42]) {
        difference() { on_end(n) translate([k*s(y),s(66.3)]) circle(d=s(7.5)); body(-.35, 20); }
        if (bores) on_end(n) translate([k*s(y),s(66.3)]) circle(d=1);
      }
    } else {
      door_recess(n);
      difference() { on_end(n, 10) storm_win_2d(n); back(n, rdoor_in) body(-.6, 20); }
      difference() { on_end(n, 10) offset(line) storm_win_2d(n); back(n, rdoor_in) body(-.3, 20); }
    }
    grilles();
  }
  for (n=[0,1]) if (!is_cab(n)) door_pull(n);
  for (k=[-1,1], i=[0:2]) let(sign = i==(k<0?0:2)) intersection() {       // window bars and sign boxes, as on the open shell
    difference() { body(sign ? -.55 : -.2); body(-1.1, 20); }
    one_side(k) translate([s(wins[i]), 0]) intersection() {
      offset(.1) win_2d();
      translate([-20, sign ? s(104.5) : s(z_bar)-.35]) square([40, sign ? 20 : .7]);
    }
  }
}
module door_recess(n) difference() { on_end(n) rdoor_2d(); back(n, rdoor_in) body(0, 20); }
// Hollow: thicker walls behind the panes, starting in small steps above the chassis; ceiling much as in shell()
module shell_filled() difference() {
  union() {
    difference() {
      closed_body();
      for (n=[0,1]) apron_cut(n);
      difference() {
        union() {
          difference() { body(-wall, 20); translate([-5,-50,s(z_floor)+.01]) cube([s(L)+10,100,100]); }
          for (j=[1:6]) difference() {
            body(-wall-.15*j, 20);
            translate([-5,-50,-100+s(z_floor)+.15*(j-1)]) cube([s(L)+10,100,100]);
            if (j<6) translate([-5,-50,s(z_floor)+.15*j+.01]) cube([s(L)+10,100,100]);
          }
          intersection() { body(-wall, 20); translate([s(x_split)-5.2,-50,0]) cube([10.6,100,s(121)]); }   // room for the collar
        }
        above(135, 130, 36, 1);                               // 45 degree coves: nobody sees them
        for (n=[0,1]) if (!is_cab(n)) intersection() {       // the recessed door
          difference() { on_end(n, 10) offset(1.2) rdoor_2d(); back(n, rdoor_in) body(-1.4, 20); }
          translate([-5,-50,s(z_floor)+.01]) cube([s(L)+10,100,100]);
        }
      }
    }
    intersection() {                                         // screw blocks, as in mounts()
      body(-wall+.2, 20);
      union() { for (x=[0, s(L)-13], y=[-30,9]) translate([x, y, s(z_floor)]) cube([13, 21, 3.5]); mid_blocks(); }
    }
    door_sills();
  }
  screw_holes();
}
// Solid above the floor, and flat at the bottom of the skirt, end platforms included. Below the floor it is
// recessed like the hollow shells, with the same screw holes, so any chassis made for those fits.
module flat_feet() for (n=[0,1]) at_end(n) translate([0,0,s(z_sill)]) linear_extrude(z_coup+.2-s(z_sill)) step_2d(.45);
z_rec = s(z_floor)+.1;               // top of the recess, mm: a little room for the bridge to sag
module flat_recess() {
  intersection() {
    body(-wall, 20);
    union() {
      translate([-5,-50,-100]) cube([s(L)+10,100,100+z_rec]);                // one level: a rim would print in mid-air
      for (i=[1:5]) translate([s(L)*i/6-1,-10,0]) cube([2,20,z_rec+.3]);     // grooves, so that slicers bridge across the car, not along it
    }
  }
  screw_holes();
  for (t=trucks) translate([s(t),0,s(z_floor)]) cylinder(d=screw_pilot, h=8); // to run it on the trucks alone
  for (x=[0, s(L)]) translate([x-14,-4.75,s(z_sill)-1]) cube([28, 9.5, z_coup-s(z_sill)+1]);   // coupler boxes
}
module shell_flat() difference() { union() { closed_body(false); flat_feet(); } flat_recess(); }
module paper_shell_flat() difference() {
  union() { body(); thresholds(); for (n=[0,1]) platform(n); flat_feet(); }
  for (n=[0,1]) if (!is_cab(n)) door_recess(n);
  grilles();
  flat_recess();
}
module flat_half(front) difference() {                       // butt joint on two pins of 1.75 mm filament, 15 mm long
  intersection() { children(); side_of(front, s(x_split)); }
  for (y=[-8,8]) translate([s(x_split)-8, y, s(75)]) rotate([0,90,0]) cylinder(d=1.95, h=16);
}
// In place of a chassis: from the truck up to the top of the recess
module spacers() for (i=[0,1]) translate([i*10,0,0]) difference() {
  cylinder(d=7, h=z_rec-7); translate([0,0,-1]) cylinder(d=screw_clear, h=9);
}

// ================= Output =================
// Slow to work out: tools/build.py does them once, in the folder pre, and every part and check that needs them reads them from there
pre = "";
module the(name) if (pre=="") children(); else import(str(pre, "/", name, "_", car, ".nef3"));
module the_shell() the("shell") shell();
module the_interior() the("interior") interior();

module assembly() {
  color("silver") shell();
  color("#444") chassis();
  color("orange") interior();
  for (t=trucks) translate([s(t),0,0]) rotate(t<L/2 ? 0 : 180) {
    color("#333") truck();
    color("#987") for (k=[-1,1]) translate([k*s(wheelb)/2,0,wheel_d/2]) wheelset();
  }
}
// Whole car fused into one solid, for sharing and viewing. Parts overlap by a few hundredths of a
// millimetre so that they join; the bearing cups are filled. Not meant for assembly.
module display() translate([0,0,.8]) {
  the_shell();
  translate([0,0,.02]) chassis();
  translate([0,0,-.01]) tray();
  for (n=[0,1], k=[-1,1]) translate([0,0,-.1]) corner(n, k);
  for (t=trucks) translate([s(t),0,.03]) rotate(t<L/2 ? 0 : 180) {
    truck();
    for (i=[-1,1]) translate([i*s(wheelb)/2,0,wheel_d/2]) {
      wheelset();
      for (k=[-1,1]) translate([0,k*12.4,0]) rotate([90,0,0]) cylinder(d=2.8, h=1.6, center=true);
    }
  }
}
module diag() rotate(plate_angle) translate([-s(L)/2,0,0]) children();
if (part=="assembly")           assembly();
else if (part=="shell")         diag() translate([0,0,-s(z_sill)]) the_shell();
else if (part=="shell_front")   translate([0,0,-s(z_sill)]) closed_front() the_shell();
else if (part=="shell_rear")    translate([-s(x_split),0,-s(z_sill)]) shell_rear() the_shell();
else if (part=="paper_shell")       diag() translate([0,0,-s(z_sill)]) the("paper_shell") paper_shell();
else if (part=="paper_shell_front") translate([0,0,-s(z_sill)]) shell_front() the("paper_shell") paper_shell();
else if (part=="paper_shell_rear")  translate([-s(x_split),0,-s(z_sill)]) shell_rear() the("paper_shell") paper_shell();
else if (part=="interior")       diag() translate([0,0,-s(z_floor)]) tray();                 // the corner pieces are in "seats"
// interior halves meet in the middle of the second doorway
else if (part=="interior_front") translate([0,0,-s(z_floor)]) intersection() { tray(); side_of(true, s(doors[1])); }
else if (part=="interior_rear")  translate([-s(doors[1]),0,-s(z_floor)]) intersection() { tray(); side_of(false, s(doors[1])); }
else if (part=="seats")          translate([0,0,-s(z_floor)]) seats_plate();
// chassis parts are turned over: flat floor on the bed
else if (part=="chassis")       diag() rotate([180,0,0]) translate([0,0,-s(z_floor)]) chassis();
else if (part=="chassis_front") rotate([180,0,0]) translate([0,0,-s(z_floor)]) chassis_half(true);
else if (part=="chassis_rear")  rotate([180,0,0]) translate([0,0,-s(z_floor)]) chassis_half(false);
else if (part=="truck")         rotate([180,0,0]) translate([0,0,-z_top]) truck();            // turned over, as printed: it stands on its flat top
else if (part=="wheels")        wheels();
else if (part=="truck_clip")    rotate([180,0,0]) translate([0,0,-z_top]) truck(clip=true);   // turned over as well
else if (part=="wheels_solid")  wheel_plate(7, 6.5) { solid_wheel(); solid_axle(); }
else if (part=="wheels_hollow") wheel_plate(6, 6) { hollow_wheel(); hollow_axle(); }
else if (part=="display")       display();
else if (part=="coupler_bar")   coupler_bar(gap);
else if (part=="coupler_hook")  couplers(gap);
else if (part=="save_shell")            render() shell();
else if (part=="save_interior")         render() interior();
else if (part=="save_shell_filled")     render() shell_filled();
else if (part=="save_shell_flat")       render() shell_flat();
else if (part=="save_paper_shell")      render() paper_shell();
else if (part=="save_paper_shell_flat") render() paper_shell_flat();
// variants that need few or no supports
else if (part=="shell_filled")        diag() translate([0,0,-s(z_sill)]) the("shell_filled") shell_filled();
else if (part=="shell_filled_front")  translate([0,0,-s(z_sill)]) closed_front(119) the("shell_filled") shell_filled();
else if (part=="shell_filled_rear")   translate([-s(x_split),0,-s(z_sill)]) shell_rear() the("shell_filled") shell_filled();
else if (part=="shell_flat")          diag() translate([0,0,-s(z_sill)]) the("shell_flat") shell_flat();
else if (part=="shell_flat_front")    translate([0,0,-s(z_sill)]) flat_half(true) the("shell_flat") shell_flat();
else if (part=="shell_flat_rear")     translate([-s(x_split),0,-s(z_sill)]) flat_half(false) the("shell_flat") shell_flat();
else if (part=="paper_shell_flat")       diag() translate([0,0,-s(z_sill)]) the("paper_shell_flat") paper_shell_flat();
else if (part=="paper_shell_flat_front") translate([0,0,-s(z_sill)]) flat_half(true) the("paper_shell_flat") paper_shell_flat();
else if (part=="paper_shell_flat_rear")  translate([-s(x_split),0,-s(z_sill)]) flat_half(false) the("paper_shell_flat") paper_shell_flat();
else if (part=="spacers")             spacers();
// short piece of the shell, to try the window bars and both ceiling heights before printing a car
else if (part=="shell_test") translate([-s(cx[0])+18.45,0,-s(z_sill)]) intersection() { the_shell(); translate([s(cx[0])-18.45,-50,0]) cube([51,100,100]); }
// interference checks: each should come out empty
else if (part=="check_chassis") intersection() { the_shell(); translate([0,0,-.02]) chassis(); }
else if (part=="check_insert")  intersection() { the_shell(); translate([0,0,-3]) chassis(); }
else if (part=="check_joint")   intersection() { closed_front() the_shell(); translate([.02,0,0]) shell_rear() the_shell(); }
// interior in place; and, in check_lower, the shell on its way down over the tray, with the corner pieces already in it
else if (part=="check_interior") {
  intersection() { union() { the_shell(); closed_front() the_shell(); chassis(); } translate([0,0,.02]) the_interior(); }
}
else if (part=="check_lower") for (z=lower) intersection() {
  union() { the_shell(); closed_front() the_shell(); for (n=[0,1], k=[-1,1]) translate([0,0,.02]) corner(n, k); }
  translate([0,0,-z]) tray();
}
else if (part=="check_lap")     intersection() { chassis_half(true); translate([.02,0,0]) chassis_half(false); }
else if (part=="check_swing")   intersection() {
  union() { translate([0,0,.02]) chassis(); the_shell(); }
  for (t=trucks, a=swing) translate([s(t),0,0]) rotate(a + (t<L/2 ? 0 : 180)) {
    truck(clip=gear!="metal"); on_axles() gear_set(); }
}
else if (part=="check_clip")    intersection() { truck(clip=true); on_axles() gear_set(); }       // wheelsets in place; down: on their way in from below,
else if (part=="check_clip_in") intersection() { truck(clip=true); for (d=down) translate([0,0,-d]) on_axles() gear_set(journal_d-clip_grip-.05); }   // with a thinner axle that passes the clips
else if (part=="check_glue")    intersection() {                                                  // the solid axle in both of its wheels. push: shifts it along, for a control
  translate([0,0,-socket+.01+push]) scale([1,1,(wheel_gap+2*socket-.02)/(wheel_gap+2*socket)]) solid_axle();
  union() { mirror([0,0,1]) solid_wheel(); translate([0,0,wheel_gap]) solid_wheel(); }
}
else if (part=="check_screws")  intersection() {                                                  // M2 x 6 in the shell, with the way in for a screwdriver as wide as the
  union() { the_shell(); chassis(); the_interior(); }                                                     // head. The core of the thread is thinner than its hole: what it touches is in the way
  union() {
    at_shell_screws() translate([0,0,s(z_floor)-screw_grip]) { cylinder(d=1.5, h=6); translate([0,0,-15.02]) cylinder(d=head_d, h=15); }
    for (n=[0,1]) at_end(n) translate([x_pin,0,z_coup-coup_t]) { cylinder(d=1.5, h=6); translate([0,0,-15.02]) cylinder(d=head_d, h=15); }
  }
}
// the couplers on their screws, turned each way, against the car and its trucks
else if (part=="check_coupler") intersection() {
  translate([s(L)-x_pin,0,0]) for (a=turns) rotate(a) coup_room(2*x_pin+gap, z_coup);
  union() { the_shell(); chassis(); for (a=swing) translate([s(trucks[1]),0,0]) rotate(a+180) { truck(clip=gear!="metal"); on_axles() gear_set(); } }
}
// two cars coupled on a curve: this one's far end, and another's near end, which tools/build.py places: pose = [x, y, angle] of its axes from this one's
else if (part=="check_coupled") { intersection() { far_end(); near_end(); }  intersection() { coupled_bar(); union() { far_end(); near_end(); } } }
// one detachable coupler in the other. move: shifted, mm; tilt: turned about the middle of the joint, degrees
else if (part=="check_hook")    intersection() { coupler_hook(gap); translate([0,0,coup_h/2]) translate(move) rotate(tilt) translate([0,0,-coup_h/2]) rotate(180) coupler_hook(gap); }
module near_end() translate([pose[0],pose[1],0]) rotate(pose[2]) intersection() { union() { the_shell(); chassis(); } translate([-10,-50,0]) cube([50,100,100]); }
module far_end() intersection() { union() { the_shell(); chassis(); } translate([s(L)-40,-50,0]) cube([50,100,100]); }
module coupled_bar() let(a=[s(L)-x_pin,0], d=[pose[0]+x_pin*cos(pose[2]), pose[1]+x_pin*sin(pose[2])]-a) translate(a) rotate(atan2(d[1],d[0])) coup_room(norm(d), z_coup);
turns = [-27,-14,0,14,27];  pose = [s(L)+gap,0,0];  move = [0,0,0];  tilt = [0,0,0];
head_d = 5;
lower = [.5,1,2,3,4,5,7,9,11,13,16,19,22,25,28];
swing = [-12,0,12];  gear = "metal";  down = [.5:.5:12];  push = 0;                              // gear: metal, solid or hollow
module on_axles() for (k=[-1,1]) translate([k*s(wheelb)/2,0,wheel_d/2]) children();
module gear_set(d=journal_d) if (gear=="metal") wheelset(); else { clip_wheelset(gear=="hollow", $jd=d); }
