# How these scrolls are made

This page goes with my first passes over PHerc. 139, 332, 842, 1451, 1667 and Paris 4. The numbers of one scroll stand in its own NOTES.md.

## From the scan to flat turns

1. **Reading.** The public winding surface model v3 reads the scan at 7.9 to 9.6 µm, in tiles of 192 voxels, one every 96. Inside a tile its phase is a whole number on each sheet. But every tile starts counting anywhere.
2. **Counting.** My program gives every place on a sheet a whole number, and neighbouring places vote on it. For two places up to 1 mm apart, every tile that sees both says how many sheets lie between them, and the vote counts by how many tiles agree. Votes that stay broken lose weight from round to round, so a few wrong ones can't bend a sheet. On Paris 4 it's cheaper to skip a number than to give two sheets the same one, so there's room where a sheet is missing. Nobody traces a surface or sets a seed. The centre line goes in too: on 842 and 1667 my program found it, for the rest the Vesuvius Challenge set it by hand.
3. **Laying flat.** Places with the same number are laid into the plane as rigidly as possible, then every node goes back onto its own sheet. On Paris 4 it moves at most 96 µm along the normal. It stays when papyrus lies within 29 µm. Where two pieces have one number and don't fit into one flat sheet, the smaller one goes into `second_layers/`, or out when it's closer than 48 µm.
4. **Creases.** Where a sheet is creased or crushed, points are missing. Laying it flat pushes the two sides of the gap together and hides the papyrus between them. On PHerc. 1667 a second step moves them apart again by whole grid steps. On the five older scrolls the creases are still closed. They hide 963 cm² on PHerc. 139, 687 on 842, 544 on version 1.2 of Paris 4, 208 on 1451 and 32 on 332. So take distances from the scan and not from the picture.
5. **Holes and air.** Over a hole a turn runs on when both sides have its number, and the place is marked. What runs through air goes out. The wall of the scroll's case has no fibres and goes out too, on PHerc. 1667 all along the edge. That isn't done yet on the older five.
6. **Cuts.** From one node to the next a turn should run along the layers of the scan, so the way across them is measured at each step. The direction of the layers comes from the structure tensor of the scan at both ends, so from where the grey values change most. The model that made the count isn't asked. A sheet with its gap is 8 to 10 voxels thick. So it's cut where the way across is 10 voxels or more, or 9 over a missing node. That's at 9.4 to 9.6 µm a voxel. For PHerc. 842 at 7.9 µm it's 12 and 11.
7. **Weighing.** Two sheets without a gap look like one to the model. So the grey values above air are summed up from one sheet to the next, averaged along the sheet and compared with the weight of one. On Paris 4 that helps to make the first numbers, on PHerc. 1667 it's a check after the count. There my first count took what looks like a glued joint for a turn. The team's sheets showed it, the place weighs 1.7 times as much as the turns around it, and that turn went out.
8. **Ink.** A public ink model reads the layers around each turn. For PHerc. 1667 it's the Vesuvius Challenge's ink_canonical_2um, for Paris 4 its ink volume, for the others Studio by Priyank Aranke.

## How often it fails

- **The count.** On Paris 4 the team counted steps from sheet to sheet by hand. Of the 1,713 with both sheets in version 1.2 97.1% are right.
- **The cut.** On Paris 4 it had seen 9 of 16 faults, it misses a surface that slides over slowly. Of 20 places it cut, 15 were faults and 5 were good papyrus.

## How these faults are counted

Windows of 5 x 5 mm are drawn at random, with the seed written down first. A general image model follows every line in them on the enlarged scan, twice, and the second pass doesn't get the list of the first. A fault is a place where the line goes over to another sheet or cuts off a fold. For Paris 4 it's 40 random pieces of 1 cm, checked once.

Two passes also tell how many are missed. If they find n1 and n2 faults and m are the same, there are about n1 x n2 / m. That's only right when they miss by chance, and both miss the hard places. So two search programs look for more, and what they point at is judged again blind, mixed with random places. On PHerc. 332 they had found only 6 of the 57 known faults, so most of the unknown ones escape them too.

## What the words mean

- **Papyrus** is every voxel above the Otsu level of the scan, the grey value that parts it best from air.
- It **has a turn** when one lies within 77 µm (75 for PHerc. 139). So the missing share can be more: a missed sheet that touches one of mine counts as found. The page of all scrolls has the share within 50 µm too.
- **Area** is counted with every grid point as a small square, and again with only the squares that have all four corners, a few percent less.

## What the folders hold

Every NOTES.md lists the files of its own scroll.

- `turns/`: one mesh for each turn (tifxyz, opens in VC3D). Its `mark.tif` is 1 where papyrus is near, 2 over a hole, 3 where it's stretched more than 1.5 times, 4 where the number may be wrong: the winding model contradicts it, it lies beside a cut, or the surface slants across the layers.
- `pictures/` and `ink/`: every turn laid flat, papyrus with ink and the ink alone.
- `second_layers/`: pieces with the number of a turn that lie outside of it. Most of them are parts the turn itself is missing, on the older scrolls 66 to 82% of their area. So load them together with the turn.
- `creases.csv` (PHerc. 1667): places where the grid is still too short.
- `turns.csv`: area, planes and marks of every turn.
- `by_lot.csv`: the faults from the random windows. `by_lot_search.csv` (not for every scroll): what the search programs pointed at. For Paris 4 it's `compare/`.
- `known_places.csv`: places other people named or that are known from other tests, for PHerc. 1667 the window faults too.
- `locate.py`: which turn a point or a segment lies on.

## What this can't show

- A sheet that's missed everywhere shifts every number outside of it, and no line shows that. Only other people's lines and sheets do.
- The ink model also marks some fibres and cracks.

The code follows under MIT in January 2027. Thanks to the Vesuvius Challenge, to Sean Johnson and the team for the winding model and to Priyank Aranke for Studio.
