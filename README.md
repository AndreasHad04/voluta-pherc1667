# VOLUTA PHerc. 1667: a first pass, 41 turns with ink, 25 to 28% of the papyrus still missing

[![Strip](figures/strip.jpg)](https://andreashad04.github.io/voluta-pherc1667/)
*Violet lies over a hole, yellow is stretched, orange may have the wrong number.*

**[Open the strip in your browser](https://andreashad04.github.io/voluta-pherc1667/)**, [roll it open](https://andreashad04.github.io/voluta-pherc1667/unroll/) or watch [the film](https://andreashad04.github.io/voluta-pherc1667/film/).

This is a first pass over Scroll 4 from the public 2.4 µm scan (volume 20251217075048, places are z, y, x in its voxels). I used two public models, winding model v3 by Sean Johnson and the team for the sheets and the team's [ink_canonical_2um](https://huggingface.co/scrollprize/ink_canonical_2um) for the ink. It's 41 turns with 1,023 cm² (977 by full squares). Side by side they're 1.6 m long, laid flat up to 9.6 cm high, and 28% of that is holes.

25 to 28% of the papyrus is on none of my turns (none within 77 µm). With a stricter limit of 50 µm it's 42 to 44%. In many places a turn jumps to the sheet next to it, so look at the scan first.

![Ink](figures/ink.jpg)
*Turns 23 and 22 with the ink as the model gave it, white is a hole. The [release page](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest) has the ink of every turn at 9.6 µm a pixel.*

## Use a turn

I made it for people who fit or check a numbering. Each turn is a folder in `turns/`, as tifxyz for VC3D. Every point has a turn number, and `mark.tif` says when not to trust it: 1 papyrus is near, 2 over a hole, 3 stretched, 4 the number may be wrong. Leave out 2 to 4 and you keep 87% of the area (there's a zip with only mark 1), but it helps little: beside the team's sheets 96% of the points with mark 1 are right and 87% with mark 4.

`locate.py` tells on which turns your segment lies, and `turnmap.py` where your numbers and mine part.

![Glued joint](figures/joint.jpg)
*On turn 17 it looks like two papyrus sheets are glued together, the new one is green, the old one orange.*

## How good is it?

- **Against the 19 sheets the team published** (turns 11 to 41). 63% of their points have the right turn of mine within 38 µm, fewer the further out. Where a turn is near, its number is right at 95%. I used them once to mend the count, so it's no clean test.
- **Against [Forrest's unrolling](https://dl.ash2txt.org/community-uploads/forrest/volcomp/PHerc1667/segments/max-unroll-20261227/).** Where the two meet they have the same number on 96.3% of the area. Both use the same winding model, so that's no proof.
- **In 20 random windows.** Checked line by line, twice. On 168 cm of line there are 36 places where a turn jumps to another sheet or cuts a fold short, 14 of them without a mark. That's one every 2.2 cm on turns 2 to 10 and every 6.0 cm further out. With the missed ones it's about 50, maybe up to 100.
- **Where it's bad.** Between planes 6,500 and 9,000 the core is crushed, 25% of turns 4 to 14 is missing there. Turns 37 to 42 are only pieces. From turn 26 outwards one side is torn.
- **The ink** is what a model sees, and no papyrologist has looked at it. 89 fields are only dark, without letters (`ink_dark_fields.csv`).

![Scan](figures/section.jpg)
*A: 24 mm of turn 25 laid flat, and the same line in plane 16,653 of the scan with my turn as dots. It's a random piece without holes or known faults (3 of the 41 turns have one). B: a counted fault on turn 24 (plane 26,970). In the ring my turn drops onto the sheet below.*

## More

- [METHOD.md](METHOD.md) says how it's made, [NOTES.md](NOTES.md) has every measurement and file.
- Others on this scroll: [scrollturns](https://github.com/NikhilGogu/scrollturns), [windvote](https://github.com/Polymindefinitivo/windvote), [the 88 keV surfaces by cwklurks](https://github.com/cwklurks/pherc1667-88kev-alignment). Thanks to them, Forrest and the team.

Scripts are MIT, everything else is CC BY-NC 4.0 like the scans it comes from. The program follows in January 2027.
