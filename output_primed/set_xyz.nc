(set_xyz - crate1 v0.15.1)
(programs G55 -> machine X18.184 Y68.584 Z-1.700)
(XY0 = fence corner; Z0 = top of 11.95 stock on slats)
(no touching needed - works through tool offsets)
(all crate2 files select G55; spoilboard G54 untouched)
(re-run only if board thickness changes)
(confirm: parks over XY0, feeds DOWN to work Z0 - tip)
(kisses the board corner. M00, CYCLE START parks)
G21 G90
G10 L2 P2 X18.184 Y68.584 Z-1.700
G55
G53 Z0
G0 X0.000 Y0.000
G0 Z5.000
G1 Z0.000 F300
M00
G53 Z0
G53 X610.000 Y30.000
M30
