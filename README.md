# VOLUTA PHerc. 1667: a first pass, 41 turns with ink, 26% of the papyrus still missing

[![The strip of PHerc. 1667](figures/strip.jpg)](https://andreashad04.github.io/voluta-pherc1667/)
*Violet lies over a hole, yellow is stretched, orange may have the wrong number.*

**[Open the strip in your browser](https://andreashad04.github.io/voluta-pherc1667/)** or [roll it open](https://andreashad04.github.io/voluta-pherc1667/unroll/) with a slider. There's also [a film](https://andreashad04.github.io/voluta-pherc1667/film/).

This is a first pass over Scroll 4 from the public 2.4 µm scan (volume 20251217075048, places are z, y, x in its voxels). My program uses two public models, winding model v3 by Sean Johnson and the team for the sheets and Studio by Priyank Aranke for the ink. It's 41 turns with 1,027 cm² (982 by full squares). Side by side they're 1.6 m long, 1.8 m with the gaps. No sheet was traced by hand.

26% of the papyrus is on none of my turns, and it can be more, a missed sheet that touches one of mine counts as found. In many places a turn jumps to the sheet next to it. Look at the scan before you build on a spot.

## What's special here

**A glued joint.** On turn 17, counted from the core, it looks like two papyrus sheets are glued together. My first count took the overlap for a turn, so it was one too high from turn 18 on. The team's sheets showed me.

![The glued joint on turn 17](figures/joint.jpg)
*The new sheet is green, the old one orange.*

**A number map.** `PHerc1667_turnmap.zarr` (release page) has the numbers of my turns as a map, also between them. Give `turnmap.py` your segment and it lists where the two part. It can be mine that's wrong there.

```
pip install -r requirements.txt
unzip -n PHerc1667_turnmap.zarr.zip
python turnmap.py PHerc1667_turnmap.zarr my_segment
```

## How good is it?

- **Against the 19 sheets the team published.** Of all their points 59% have the right turn of mine within 38 µm. Of the area I can compare more than 95% follows my turns on the inner sheets (w011 to w033), further out it's 69 to 94%. I used these sheets once to mend the count, so they don't test the numbers. They cover turns 11 to 41, nothing from outside checks turns 2 to 10 (95 cm²). I don't know if the winding model learned from them.
- **In 20 random windows.** Checked line by line in two passes that didn't see each other's marks. On 168 cm of line there are 36 places where a turn jumps to another sheet or cuts a fold short. With the missed ones it's about 50, maybe up to 100. They're in `known_places.csv`.
- **Where it's bad.** Turns 38 to 42 are only pieces. From turn 26 outwards one side is torn, from turn 35 less than half of a turn is there.
- **Do two models see the same ink?** The team read these sheets with its own model at the full 2.4 µm. Laid on my turns its map has ink at the same places: correlation 0.62 on 744 cm², 0.17 when I move it by 5 mm. Its strokes are sharper, and mine has smears it doesn't have. Studio learned from 6 of these sheets, on the other 13 it's 0.61. Both can be wrong at the same place.

The ink is what a model sees, not a reading. No papyrologist has looked at it.

## More

- [METHOD.md](METHOD.md) says how it's made, [NOTES.md](NOTES.md) has every measurement and lists the files.
- What stays: the turn numbers and the file names. There won't be another version in December.
- What it ran on: one graphics card for about 4.5 hours, 2.0 of them for the winding model.
- Others on this scroll: [scrollturns](https://github.com/NikhilGogu/scrollturns), [windvote](https://github.com/Polymindefinitivo/windvote), [the 88 keV surfaces by cwklurks](https://github.com/cwklurks/pherc1667-88kev-alignment). Thanks to them and the team.

Scripts are MIT, everything else is CC BY-NC 4.0 like the scans it comes from. The program follows in January 2027. Viewer: OpenSeadragon.
