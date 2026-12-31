# VOLUTA PHerc. 1667: 41 turns with ink, 21% of the papyrus still missing

[![Strip](figures/strip.jpg)](https://andreashad04.github.io/voluta-pherc1667/)
*Violet lies over a hole, yellow is stretched, orange may have the wrong number.*

**[Open the strip in your browser](https://andreashad04.github.io/voluta-pherc1667/)**, [roll it open](https://andreashad04.github.io/voluta-pherc1667/unroll/) or watch [the film](https://andreashad04.github.io/voluta-pherc1667/film/).

I unrolled Scroll 4 from the public 2.4 µm scan (volume 20251217075048, places are z, y, x in its voxels). I used two public models, winding model v3 by Sean Johnson and the team for the sheets and the team's [ink_canonical_2um](https://huggingface.co/scrollprize/ink_canonical_2um) for the ink. It's 41 turns with 1,023 cm². Side by side they're 1.6 m long and laid flat up to 9.6 cm high.

**Many holes are filled in version 1.1.** [PHerc1667_turns_filled.zip](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest) has the turns with 91.4 cm² of new ground. On a strip the team traced by hand, my turn now stays on one sheet over 5 mm at 88.0% of the places, before it was 79.7%.

21% of the papyrus is still on none of these turns (none within 77 µm). With a stricter limit of 50 µm it's 38%. The folder `turns/` is without the new ground, there it's 25 to 28% and 42 to 44%. In many places a turn jumps to the sheet next to it, so look at the scan first.

![Filled](figures/filled.jpg)
*Four of the 40 new places I looked at, before and after. Old ground is green, new ground orange. In the last one the new piece has the number of turn 31 but lies on the sheet of turn 30. 4 of the 40 are wrong, at 6 more I couldn't tell.*

![Ink](figures/ink.jpg)
*Turns 23 and 22 with the ink as the model gave it, white is a hole. The [release page](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest) has the ink of every turn at 9.6 µm a pixel.*

## Use a turn

Each turn is a folder in `turns/`, as tifxyz for VC3D. `mark.tif` says when not to trust a point: 1 papyrus is near, 2 over a hole, 3 stretched, 4 the number may be wrong. Leave out 2 to 4 and you keep 87% of the area, there's a zip for that. It's only a small help: beside the team's sheets 96% of the points with mark 1 are right and 87% with mark 4.

`locate.py` tells on which turns your segment lies, and `turnmap.py` where your numbers and mine part.

![Glued joint](figures/joint.jpg)
*On turn 17 it looks like two papyrus sheets are glued together, the new one is green, the old one orange.*

## How good is it?

- **Against the 19 sheets the team published** (turns 11 to 41). 63% of their points have the right turn of mine within 38 µm, fewer the further out. Where a turn is near, its number is right at 95%. I used them once to mend the count, so it's no clean test.
- **In 20 random windows.** On 168 cm of line there are 36 places where a turn jumps to another sheet or cuts a fold short, 14 of them without a mark. That's one every 2.2 cm on turns 2 to 10 and every 6.0 cm further out. With the missed ones it's about 50, maybe up to 100.
- **Where it's bad.** Between planes 6,500 and 9,000 the core is crushed, 25% of turns 4 to 14 is missing there. Turns 37 to 42 are only pieces. From turn 26 outwards one side is torn.
- **The ink** comes from a model. 89 fields are only dark, without letters (`ink_dark_fields.csv`).

![Scan](figures/section.jpg)
*A: 24 mm of turn 25 laid flat, and the same line in plane 16,653 of the scan with my turn as dots. It's a random piece without holes or known faults (3 of the 41 turns have one). B: a counted fault on turn 24 (plane 26,970). In the ring my turn drops onto the sheet below.*

## More

- [METHOD.md](METHOD.md) says how it's made, [NOTES.md](NOTES.md) has every measurement and file.
- Others on this scroll: [scrollturns](https://github.com/NikhilGogu/scrollturns), [windvote](https://github.com/Polymindefinitivo/windvote), [the 88 keV surfaces by cwklurks](https://github.com/cwklurks/pherc1667-88kev-alignment). Thanks to them, Forrest and the team.

Scripts are MIT, everything else is CC BY-NC 4.0 like the scans it comes from. The program follows in January 2027.
