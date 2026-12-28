# VOLUTA PHerc. 1667: a first pass, 41 turns with ink, 25.1% of the papyrus still missing

[![The strip of PHerc. 1667](figures/strip.jpg)](https://andreashad04.github.io/voluta-pherc1667/)
*Violet lies over a hole, yellow is stretched, orange may have the wrong number.*

**[Open the strip in your browser](https://andreashad04.github.io/voluta-pherc1667/)** or [roll it open](https://andreashad04.github.io/voluta-pherc1667/unroll/) with a slider. There's also [a film](https://andreashad04.github.io/voluta-pherc1667/film/).

This is a first pass over Scroll 4 from the public 2.4 µm scan (volume 20251217075048, places are z, y, x in its voxels). My program uses two public models, winding model v3 by Sean Johnson and the team for the sheets and Studio by Priyank Aranke for the ink. No sheet was traced by hand. It's 41 turns with 1,039 cm² (992 by full squares). Side by side they're 1.6 m long and 8.4 cm high, and 24% of that is holes.

25.1% of the papyrus is on none of my turns, and in many places a turn jumps to the sheet next to it. Look at the scan before you build on a spot.

## Use a turn

Every folder in `turns/` is one turn as tifxyz, VC3D opens it as it is. `mark.tif` says what stands behind each point: 1 papyrus is near, 2 over a hole, 3 stretched, 4 the number may be wrong. Leave out 2 to 4 and 86% of the area stays. I put the same files on the [release page](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest).

`second_layers/` has 45 small pieces (9.2 cm²) whose number isn't sure or whose place is taken. `creases.csv` lists the creases that are still closed.

`python locate.py turns my_segment` tells on which turns your own segment lies.

## What's special here

**A glued joint.** On turn 17, counted from the core, it looks like two papyrus sheets are glued together. My first count took the overlap for a turn, so it was one too high from turn 18 on. The team's sheets showed me, and scrollturns names the same place. Seen from the written side the sheet nearer the core lies on top, so right over left. In most Greek rolls it's left over right, so I'd be glad if a papyrologist had a look.

![The glued joint on turn 17](figures/joint.jpg)
*The new sheet is green, the old one orange.*

**A number map.** `PHerc1667_turnmap.zarr` (release page) has the numbers of my turns as a map, also between them. `turnmap.py` lists where your segment and the map part. It can be mine that's wrong there.

## How good is it?

- **Against the 19 sheets the team published.** 63% of their points have the right turn of mine within 38 µm. Where a turn is near, its number is right at 94%. I used these sheets once to mend the count, so they don't test the numbers. They cover turns 11 to 41.
- **Against another unrolling.** [Forrest](https://dl.ash2txt.org/community-uploads/forrest/volcomp/PHerc1667/segments/max-unroll-20261227/) unrolled this scroll too. Where his surface and mine meet they have the same number on 95.7% of the area. `where_two_part.csv` lists the areas of 1 mm² and more where they part, and all of them have mark 4.
- **In 20 random windows.** Checked line by line by a general image model, in two passes that didn't see each other's marks. On 168 cm of line there are 36 places where a turn jumps to another sheet or cuts a fold short. That's one every 2.2 cm on turns 2 to 10 and one every 6.0 cm further out. With the missed ones it's about 50 in these windows, maybe up to 100.
- **Where it's bad.** Between planes 6,500 and 9,000 the core is crushed, and 25% of turns 4 to 14 is missing there. The pieces that went back into them have mark 4. Turns 37 to 42 are only pieces. From turn 26 outwards one side is torn.
- **The ink.** The team's own ink of these sheets lies at the same places as mine (correlation 0.62 on 744 cm², 0.17 when I move it by 5 mm). Both can be wrong at the same place.

![The sheet beside the scan](figures/section.jpg)
*A: 24 mm of turn 25 laid flat, and the same line in plane 16,653 of the scan with my turn as dots. It's drawn at random from pieces with no holes and no known fault, and only 3 of the 41 turns have one. B: a counted fault on turn 24 (plane 26,970). In the ring the sheet ends and my turn drops onto the one below.*

The ink is what a model sees, not a reading. No papyrologist has looked at it.

## More

- [METHOD.md](METHOD.md) says how it's made, [NOTES.md](NOTES.md) has every measurement and the list of files.
- The turn numbers and file names stay. There won't be another version in December.
- Others on this scroll: [scrollturns](https://github.com/NikhilGogu/scrollturns), [windvote](https://github.com/Polymindefinitivo/windvote), [the 88 keV surfaces by cwklurks](https://github.com/cwklurks/pherc1667-88kev-alignment). Thanks to them, Forrest and the team.

Scripts are MIT, everything else is CC BY-NC 4.0 like the scans it comes from. The program follows in January 2027. Viewer: OpenSeadragon.
