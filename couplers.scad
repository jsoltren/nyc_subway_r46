// Couplers for the R46, from the Acela model: https://github.com/jsoltren/acela-express (shared.scad, as of 2027-01-01). r46.scad includes this file.
// Everything that depends on the car is in the first block: to use them on another model, copy the file and change that.
//   coupler_bar: one bar from car to car, for cars that stay together, as in the real four-car sets
//   coupler_hook: two of these make the same bar, and come apart by lifting one car. Each has a tab and a slot, so that all are alike and either
//   end of a car goes to either end of another
// Both hang below the seat under the chassis, and turn on their screws. gap: between the ends of the two cars, mm. z = 0 is against the seat.

/* [Couplers: the car] */
gap      = 4;     // distance between the ends of the two cars, mm. Enough for an 18 in radius, where the trucks reach their stops
x_pin    = 9;     // coupler screw, mm from the end of the car
coup_t   = 4.1;   // height left above the screw head. An M2 x 6 then goes 1.9 mm into the chassis and ends level with its floor

/* [Couplers: the fit] */
coup_fit = .16;   // detachable ones: play between tab and slot, each side, mm. More: looser. On the Acela 0.2 without a catch fell apart, 0.12 with a hard catch was too tight for a child
leaf_t   = .6;    // thickness of the spring of the catch, mm. Less: softer

/* [Hidden] */
coup_h = 6;                                                  // height, mm
coup_w = 8.8;                                                // width of the eye, flat against the seat
coup_edge = .3;                                              // bevel along the top and bottom edges, mm, against the squashed first layer
hook_rim = [.2, .45, 1.8];                                   // toward the top and bottom the tab gets thinner by this much on each side, and the slot wider by this much, over this height. So they find each other, and can rock
function coup_bevel(z) = max(0, coup_edge-z);
module coup_layers(z0) for (i=[0:round(z0/.12)]) let($z=i*.12) translate([0,0,$z]) linear_extrude(coup_h-2*$z) children();      // a step for each layer of the print, $z from the top or bottom
module coup_screw(x) translate([x,0,-1]) { cylinder(d=2.4, h=coup_h+2); translate([0,0,1+coup_t]) cylinder(d=5.7, h=coup_h); }
module coupler_bar(gap) let(l=2*x_pin+gap) difference() {
  coup_layers(coup_edge+.06) offset(delta=-coup_bevel($z)) hull() for (i=[-1,1]) translate([i*l/2,0]) circle(d=coup_w);
  for (i=[-1,1]) coup_screw(i*l/2);
  translate([0,0,coup_h-.5]) linear_extrude(1) text(str(gap), size=4.5, halign="center", valign="center");
}
// The joint is halfway between the cars. Seen from above: a T-shaped tab beside a slot of the same shape. Turned by 180 degrees one fits the other.
// The shoulders of the T are square to the pull, so it does not spread the slot, and two tabs side by side cannot turn out of their slots
hook_y = 2.35;                                               // middle of tab and slot, from the center line
hook_n = 2.2;  hook_h = 3.8;                                 // width of the tab's neck and of its head
hook_x = [2.3, 4.3];                                         // the head, from the joint
hook_f = .2;                                                 // each half ends this far before the joint
hook_w = 6.6;                                                // half width of the block around them
hook_b = 6.2;                                                // and its length
hook_c = [2.6, 2.1];                                         // its corners at the joint are cut back from this far along, by this much across
module hook_block(i) hull() for (k=[-1,1]) { translate([i*hook_f-.005,k*(hook_w-hook_c[1])-.005]) square(.01); translate([i*hook_c[0]-.005,k*hook_w-.005]) square(.01); translate([i*hook_b-.005,k*hook_w-.005]) square(.01); }
module hook_tab() offset(r=.25) offset(delta=-.25) { translate([-1,hook_y-hook_n/2]) square([1+hook_x[1],hook_n]); translate([hook_x[0],hook_y-hook_h/2]) square([hook_x[1]-hook_x[0],hook_h]); }
module hook_2d(gap, z, fit) let(k=max(0, 1-z/hook_rim[2])) {
  difference() {
    offset(delta=-coup_bevel(z)) hull() { translate([-x_pin-gap/2,0]) circle(d=coup_w); hook_block(-1); }
    intersection() { rotate(180) offset(delta=fit+k*hook_rim[1]) hook_tab(); translate([-hook_x[1]-fit,-20]) square(40); }
    translate([-hook_f-k*hook_rim[1],-20]) square([20,40]);
  }
  offset(delta=-k*hook_rim[0]) hook_tab();
}
// The catch, which keeps the halves from sliding apart up or down: the end of the slot is a leaf spring with a ridge across it, and the tip of the tab has a groove
leaf_gap = .75;                                              // room behind the spring: more than it ever needs, or it jams when the cars are pushed together
leaf_y = 2.6;                                                // it is rooted here, and its free end is at the outside of the slot
catch_g = [.2, .75];                                         // groove: depth, and half height of its bottom. More depth: holds harder
catch_r = .25;                                               // ridge: half height of its crest. The difference is how far one car can ride higher before it meets the slope
catch_s = 1.8;                                               // both slopes: height for each mm of depth. More: gentler
catch_p = .05;                                               // the spring is pressed back this far at rest
ridge = true;
assert(leaf_gap >= 2*coup_fit+catch_g[0]+catch_p+.15);
module leaf_cut(fit) let(a=-hook_x[1]-fit, o=-hook_y-hook_h/2-fit) translate([0,0,-1]) linear_extrude(coup_h+2) offset(r=.2) offset(delta=-.2) {
  translate([a-leaf_t-leaf_gap,o]) square([leaf_gap,leaf_y-o]);
  translate([a-leaf_t-leaf_gap,o]) square([leaf_t+leaf_gap+.5,.7]);
  translate([a,-hook_y]) square([.5,leaf_y+hook_y]);
}
module hook_across(y) translate([0,y[1],coup_h/2]) rotate([90,0,0]) linear_extrude(y[1]-y[0]) children();
module leaf_ridge(fit) let(h=2*fit+catch_g[0]+catch_p, x=-hook_x[1]-fit) hook_across([-hook_y-1.3,-hook_y+1.3]) polygon([[x-.1,-catch_r-catch_s*h],[x,-catch_r-catch_s*h],[x+h,-catch_r],[x+h,catch_r],[x,catch_r+catch_s*h],[x-.1,catch_r+catch_s*h]]);
module tab_groove() let(x=hook_x[1], g=catch_g[0], w=catch_g[1]) hook_across([0,2*hook_y]) polygon([[x+1,-w-catch_s*(g+1)],[x-g,-w],[x-g,w],[x+1,w+catch_s*(g+1)]]);
module coupler_hook(gap, fit=coup_fit) {
  difference() {
    coup_layers(hook_rim[2]) hook_2d(gap, $z, fit);
    coup_screw(-x_pin-gap/2);  leaf_cut(fit);  tab_groove();
  }
  if (ridge) leaf_ridge(fit);
}
module couplers(gap) for (i=[0,1]) translate([0,i*15,0]) coupler_hook(gap);                  // a pair
// The room that either kind takes up, from its screw toward a second one at distance l, when its seat is at height z
module coup_room(l, z) translate([0,0,z-coup_h-.02]) linear_extrude(coup_h) {
  hull() for (x=[0,l]) translate([x,0]) circle(d=coup_w);
  for (i=[0,1]) hull() { translate([i*l,0]) circle(d=coup_w); translate([l/2,0]) hook_block(2*i-1); }
}
