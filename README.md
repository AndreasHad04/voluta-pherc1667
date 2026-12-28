# VOLUTA PHerc. 1667: a first pass, 41 turns with ink, 25 to 28% of the papyrus still missing

[![The strip of PHerc. 1667](figures/strip.jpg)](https://andreashad04.github.io/voluta-pherc1667/)
*Violet lies over a hole, yellow is stretched, orange may have the wrong number.*

**[Open the strip in your browser](https://andreashad04.github.io/voluta-pherc1667/)** or [roll it open](https://andreashad04.github.io/voluta-pherc1667/unroll/) with a slider. There's also [a film](https://andreashad04.github.io/voluta-pherc1667/film/).

This is a first pass over Scroll 4 from the public 2.4 µm scan (volume 20251217075048, places are z, y, x in its voxels). My program uses two public models, winding model v3 by Sean Johnson and the team for the sheets and the team's [ink_canonical_2um](https://huggingface.co/scrollprize/ink_canonical_2um) for the ink. No sheet was traced by hand. It's 41 turns with 1,023 cm² (977 by full squares). Side by side they're 1.6 m long, laid flat up to 9.6 cm high, and 28% of that is holes.

25 to 28% of the papyrus is on none of my turns (none within 77 µm). With a stricter limit of 50 µm it's 42 to 44%. In many places a turn jumps to the sheet next to it, so look at the scan first.

![The ink on turns 23 and 22](figures/ink.jpg)
*Turns 23 and 22 with the ink as the model gave it, white is a hole. `PHerc1667_ink.zip` on the [release page](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest) has the ink of every turn at 9.6 µm a pixel.*

## Use a turn

I made it for people who fit or check a numbering of this scroll. Every point has a turn number and a mark that says when not to trust it. Each turn is a folder in `turns/`, as tifxyz for VC3D. The surface lies about 24 µm from the middle of the sheet towards the core, close to the written side. The clearest rows of ink are on turns 18, 19, 23, 31 and 36, `ink_places.csv` has the places.

`mark.tif` says what stands behind a point: 1 papyrus is near, 2 over a hole, 3 stretched, 4 the number may be wrong. Leave out 2 to 4 and you keep 87% of the area, but it helps only a little. Beside the team's sheets it's right at 96% of the points with mark 1 and at 87% with mark 4. VC3D doesn't know `mark.tif`, so the [release page](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest) also has a zip with only the points of mark 1.

`second_layers/` has 45 small pieces (9.1 cm²) whose number isn't sure or whose place is taken. `python locate.py turns my_segment` tells on which turns your segment lies.

## What's special here

**A glued joint.** On turn 17, counted from the core, it looks like two papyrus sheets are glued together, at least down to the middle. My first count took the overlap for a turn, scrollturns names the same place. I can't tell which one lies on top.

![The glued joint on turn 17](figures/joint.jpg)
*The new sheet is green, the old one orange.*

**A number map.** `PHerc1667_turnmap.zarr` on the release page has my numbers as a map. `turnmap.py` lists where your segment and the map part.

## How good is it?

- **Against the 19 sheets the team published** (turns 11 to 41). 63% of their points have the right turn of mine within 38 µm, 74% up to `w034` and only 24% further out. Where a turn is near, its number is right at 95%. I used these sheets once to mend the count, so they don't test it.
- **Against another unrolling.** Where [Forrest's](https://dl.ash2txt.org/community-uploads/forrest/volcomp/PHerc1667/segments/max-unroll-20261227/) surface and mine meet they have the same number on 96.3% of the area. Both use the same winding model, so this doesn't show that it's right. `where_two_part.csv` lists where they part, `team_other_number.csv` where the team's sheets do.
- **In 20 random windows.** Checked line by line, twice. On 168 cm of line there are 36 places where a turn jumps to another sheet or cuts a fold short, 14 of them without a mark. That's one every 2.2 cm on turns 2 to 10 and every 6.0 cm further out. With the missed ones it's about 50, maybe up to 100.
- **Where it's bad.** Between planes 6,500 and 9,000 the core is crushed, and 25% of turns 4 to 14 is missing there. Turns 37 to 42 are only pieces. From turn 26 outwards one side is torn.
- **The ink.** It's read from the 2.4 µm scan. Another model, Studio, sees ink at the same places (correlation 0.66, and 0.19 when I move it by 5 mm), but both can be wrong. 89 fields are only dark, without letters, `ink_dark_fields.csv` lists them. The ink is what a model sees, and no papyrologist has looked at it.

![The sheet beside the scan](figures/section.jpg)
*A: 24 mm of turn 25 laid flat, and the same line in plane 16,653 of the scan with my turn as dots. It's drawn at random from pieces with no holes and no known fault, and only 3 of the 41 turns have one. B: a counted fault on turn 24 (plane 26,970). In the ring the sheet ends and my turn drops onto the one below.*

## More

- [METHOD.md](METHOD.md) says how it's made, [NOTES.md](NOTES.md) has every measurement and the list of files.
- Others on this scroll: [scrollturns](https://github.com/NikhilGogu/scrollturns), [windvote](https://github.com/Polymindefinitivo/windvote), [the 88 keV surfaces by cwklurks](https://github.com/cwklurks/pherc1667-88kev-alignment). Thanks to them, Forrest and the team.

Scripts are MIT, everything else is CC BY-NC 4.0 like the scans it comes from. The program follows in January 2027.
