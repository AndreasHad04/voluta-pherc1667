# Notes on VOLUTA PHerc. 1667: how it was made and what I measured

**This is a first automatic pass, not a finished scroll.** 26 % of the papyrus is on none of the turns (25 % when the smaller
second layers count too). In places a turn jumps onto the neighbouring sheet, 2.0 % of the surface runs over holes where
no sheet was found, 1.4 % is stretched, and on 8.2 % the number of the turn is in doubt. The last three are marked,
node by node. Look at the spot in the scan before you build on it.

The [README](README.md) is the short version, [METHOD.md](METHOD.md) says how my scrolls are made. This is the long one.

In 20 random windows a turn jumps to another sheet or cuts a fold short 36 times on 168 cm of line, and 15 of these places carry no mark. With the missed ones it's about 50, maybe up to 100.

![Turns 29 to 14 of PHerc. 1667 laid flat with the output of the ink model, below the scan at a glued joint of two papyrus sheets](figures/first.jpg)

*Above, 74 cm of the strip, turns 29 to 14: the papyrus as the scan shows it, with what the ink model sees laid over it. It is the output of a model, not a reading, and nobody has edited it. Black gaps are holes in the turns or in the papyrus. The gold bars are places with 1.6 to 1.9 times the papyrus, which is what a glued joint of two sheets looks like. Below, the scan at the framed one, 15 mm of it pulled straight in two rows: the new sheet (green) begins with a free edge on the outer side of the old one (orange), and from there both lie on each other. Where dots are missing my turns have a hole.*

[![The unrolled strip of PHerc. 1667, doubtful places in colour](figures/strip.jpg)](https://andreashad04.github.io/voluta-pherc1667/)

*The whole strip in 3 rows, 1.6 m of turns, 1.8 m with the gaps between them, from the outermost turn (top left) to the core (bottom right), with the numbers of the turns. Turn 41 has no number there, its pieces stand too close to the next ones.
Below, the framed piece from near, 7.6 cm wide. In colour what this set doubts itself: violet lies over a hole, yellow is stretched, orange is
where the number is in doubt. A place without colour can be wrong too. The dark strokes are the output of an ink model. Of turns 38 to 42 only pieces are left, and from turn 26 outwards a gap comes back on the right half of every turn, where the scroll is torn. The left halves of turns 17 and 18 have many small holes, at the glued joint and one turn outside of it. Between turns 7 and 2 the ends of the turns do not reach each other. In places, for example in the middle of turn 27, the ink model lays dark smears along the fibres that do not look like strokes.*

The strip in the browser, nothing to install: <https://andreashad04.github.io/voluta-pherc1667/>

[![The closed scroll rolls open, the film](figures/film.jpg)](https://andreashad04.github.io/voluta-pherc1667/film/)

*The closed scroll rolls open, in 40 seconds ([film page](https://andreashad04.github.io/voluta-pherc1667/film/), [in 4K](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest/download/pherc1667_film_4k.mp4)). The shape, the papyrus and the ink come
from the scan and the models, faults included. The colours, the light and the table are added. The longest steps from one grid point to the next were cut after it was made. The length in it is without the gaps between the turns.*

## Why

PHerc. 1667 is a carbonised papyrus scroll from Herculaneum, and it is still rolled up. Others have unrolled it with other programs, their work stands [below](#other-sets-of-this-scroll). A voluta is one turn of a rolled papyrus.
Sheets are usually traced by hand or from a hand set seed, piece by piece. I wanted to know what happens when a computer counts all sheets of a whole scroll at
once, without a traced surface, a seed or a point set by hand, and where that breaks.

## What I tried

1. **Winding phase.** The public winding surface model v3 runs on the whole scan at 9.6 um in tiles of 192 voxels, one every 96. In
   every tile its phase is a whole number on each sheet, but each tile starts counting anywhere.
2. **One number for every sheet.** All steps from sheet to sheet that the tiles see are put together to one count for the whole scroll.
3. **Laying flat.** The points of one turn are laid into the plane as rigidly as possible, then every node is set onto its own sheet
   again. Where two layers carry one number (folds, crushed places) the smaller one goes into `second_layers`.
4. **Holes and air.** A turn runs on over a hole when the papyrus on both sides carries its number, and the place is marked. Surface
   that runs through air is cut out, so the turns have ragged edges and gaps where the scroll is torn.
5. **Cutting jumps.** The way from every point of a turn to the next one is measured across the layers of the scan. A sheet with its gap is 8 to 10 voxels thick
   at 9.6 um, so a way of 10 voxels or more across the layers (9 where a point between them is missing) means that the surface has left its sheet. There it is cut, and
   what lies beside the cut is marked as doubtful. This asks only the scan, not the winding model that made the count. Steps from one grid point to the next that are longer than 8 grid steps (1.2 mm) are cut as well. There were 117 on 20 meshes, and both ends of each went out, 210 points or 0.05 cm2. All cuts together took the turns from 1,053 to 1,027 cm2, counted on the flat grid. Measured in space the loss is 85 cm2, 7.9 %, a good part of
   it steep steps between two sheets. Such a step is long in space and only one square wide on the flat grid, so the two numbers differ.
6. **Ink.** The public Studio ink model reads the layers around every turn. Nobody has edited what it found.

What goes in besides the scan are the winding model and the centre line of the scroll, which a program of mine found in the scan. One turn too many was taken out afterwards: sheets the Vesuvius Challenge has published showed me that I had counted a glued joint as a turn. The code follows under MIT in January 2027. It ran on one graphics card for about 4.5 hours: 2.0 to read the scan with the winding model, 14 minutes for the count and its sheets, 2.3 hours for cuts, ink, weighing and pictures.

## What came out

41 flat meshes, one a turn, 1,027 cm2 over 8.4 cm of the height (planes 1,935 to 36,819 of the 2.399 um scan). Every grid point counts there for a square of 0.15 mm. When only squares with all four corners count it is 982 cm2. Side by side the turns are 1.6 m long, and the strip is 1.8 m with the gaps between them. A place on the strip, here and in `joints.csv`, is counted with the gaps. Where the torn edges of two neighbours
overlap (0.4 % of the area) the strip shows one of them, the single pictures show both.
For the most part the lines follow the sheets. These are the places where they do not:

![A plane of the scan with the turns drawn in, jumps circled](figures/plane.jpg)

*Plane 20,162 of the scan, left as it is, right with the turns drawn in (blue and green in turn, marked places in the colours of the strip above).
Below, the framed 5.4 mm, there the turns are thin dots so that the scan under them stays visible. Every line in this piece was checked, enlarged.
The 11 circles are places where a line cuts off the tip of a fold by 0.1 mm or more, leaves its sheet for another strand, or runs 0.08 mm or more beside the papyrus for 0.3 mm or more. 1 of them carries a mark of the set, 10 do not. The piece was not picked: it lies halfway out, right of the centre, on the
plane in the middle of the scroll. 4 are cut folds, 2 are steps to another strand, 5 run beside the papyrus, two of these over a hole. A line that keeps closer to its own sheet is not circled. The thick bands right of turn 25 and between turns 26 and 27 hold more papyrus than lines.*

- **Jumps.** Where the sheets are pressed or fan out, a turn can change its sheet, and the marks catch only a part of it. How many are left stands
  [below](#how-i-measured).
- **What is missing.** 26 % of the papyrus has no turn within 77 um, 25 % no second layer either. That was measured on 16 planes over the
  whole height, papyrus is every voxel above the Otsu level of the scan.
- **Marks.** `mark.tif` in every mesh folder: 1 found on papyrus (88 % of the area), 2 over a hole (2.0 %), 3 stretched more than
  1.5 times (1.4 %), 4 the number is in doubt (8.2 %): the winding model contradicts it, or the place lies beside a cut
  or where the surface slants across the layers.
- **The numbers of the turns** grow outwards by one and start at 2. Of turn 1 only a scrap held together, so the first one here is turn 2. From 11 to 41 my numbers are the ones in the names of the
  sheets the Vesuvius Challenge has published, see [below](#how-i-measured).
- **Glued joints.** At 5 places along the strip the scan holds 1.6 to 1.9 times the papyrus over 9 to 16 mm, at most heights. That is what a glued joint of two sheets
  looks like. The one on turn 17 was followed through the scan: the new sheet begins with a free edge on the outer side of the old one. For 1 to 2 cm both lie on each other, then the old sheet stops and
  the new one goes on as turn 17. The beginning of the new sheet is a piece of its own, `glued_strips/PHerc1667_t017_strip` (82.1 mm tall, 10.99 cm2). Turn 17 has a hole over a part of
  the joint, and this piece covers it. The other 4 are found by weight only, they were not followed one by one. Three more places are only about 4 mm wide, I left them out. The slider page marks the 5,
  `joints.csv` has the places, along the strip with its gaps, and z, y, x of the middle of each. The picture below is another plane of the joint on turn 17.
- **Ink.** The ink is what a model sees. It is not a reading, it also marks some fibres and cracks, and no papyrologist has looked at it. 1.6 % of the area has no ink value: thin streaks at the edges of sheets and holes and in torn places, nearly all of them narrower than 0.4 mm. There the pictures show the papyrus alone. The share with a value stands in
  `turns.csv` for every turn, the lowest is 94.2 % on `PHerc1667_t018`. The second layers have 95.7 %.

![The glued joint on turn 17 of PHerc. 1667 in one plane of the scan, the new sheet with its free edge and the old one](figures/joint.jpg)

*The glued joint on turn 17, plane 20,242 of the scan: left as it is, in the middle with the lines as thin dots, right the framed piece from near. Orange is the old sheet, green the new one. It begins at the lower right with a
free edge, on the outer side of the old one. Blue is turn 18, grey turn 16. Where the orange dots are missing, turn 17 has a hole in my mesh.*

| joint | on turn | place on the strip, from the outer end | papyrus against the turns around it | at how many heights | seen in the scan |
|---|---|---|---|---|---|
| 1 | 35 | 0.44 to 0.45 m | 1.62 times | 4 of 5 | by weight only |
| 2 | 23 | 1.16 to 1.18 m | 1.79 times | 7 of 8 | by weight only |
| 3 | 20 | 1.31 to 1.33 m | 1.85 times | 8 of 8 | by weight only |
| 4 | 17 | 1.43 to 1.45 m | 1.7 times | 6 of 8 | followed in the scan |
| 5 | 9 | 1.67 to 1.68 m | 1.85 times | 7 of 8 | by weight only |

## How I measured

**Sheets published by the team.** The Vesuvius Challenge has published 19 sheets of this scroll, each one piece of papyrus and 1 to 5.7 turns long, 1,388 cm2 in all. A sheet has to keep my numbers: they go down by one with
every turn it makes inwards. None of the sheets went into my first count, and they showed me its fault. My first count had one turn too many from turn 18 on, because a glued joint of two papyrus sheets was counted as a turn.
From sheet `w018` outwards my number was one too high at 93.8 % of the places that have a turn near. I took that turn out, so the sheets don't test my numbers any more. What follows only shows that the mend holds along every sheet.

Now 58.9 % of their 5.5 million grid points have the surface of the right turn within 38 um, and 60.8 % have some surface there. With the sheets turned by a quarter round the centre, as a control,
the right turn is there for 1.1 %. Where I have a turn within 77 um, its number is right at 94.7 % of the places, one too low at 1.8 % and one too high at 2.8 %. In my first count it was right at 20.5 %.
The gap on the torn side begins at turn 26. From sheet `w035` outwards less than half of a turn is there: 22.6 % of the points have the right turn within 38 um, on the sheets inside of it 69.2 %.

| sheet | turns long | outer end on my turn | inner end on my turn | its places that have a turn of mine near | of these with the right number |
|---|---|---|---|---|---|
| `w011` | 1.26 | 12 | 11 | 84.3 % | 97.0 % |
| `w012` | 1.28 | 13 | 12 | 85.2 % | 97.1 % |
| `w013` | 5.7 | 18 | 13 | 82.5 % | 98.6 % |
| `w018` | 5.33 | 23 | 18 | 84.9 % | 98.6 % |
| `w023` | 4.64 | 28 | 23 | 81.5 % | 98.2 % |
| `w028` | 1.3 | 28 | 27 | 85.0 % | 95.3 % |
| `w029` | 1.24 | 29 | 28 | 83.9 % | 95.4 % |
| `w030` | 1.3 | 30 | 29 | 78.7 % | 93.3 % |
| `w031` | 1.22 | 31 | 30 | 75.9 % | 92.5 % |
| `w032` | 1.2 | 32 | 31 | 71.6 % | 92.7 % |
| `w033` | 1.14 | 33 | 32 | 69.0 % | 93.3 % |
| `w034` | 1.15 | 34 | 33 | 64.7 % | 88.2 % |
| `w035` | 1.14 | 35 | 34 | 55.2 % | 79.3 % |
| `w036` | 1.09 | 36 | 35 | 42.6 % | 79.6 % |
| `w037` | 1.04 | 37 | 36 | 42.6 % | 79.6 % |
| `w038` | 1.05 | 38 | 37 | 34.1 % | 81.8 % |
| `w039` | 1.02 | 39 | 38 | 26.5 % | 80.1 % |
| `w040` | 1.0 | 40 | 39 | 19.9 % | 79.9 % |
| `w041` | 0.99 | 41 | 40 | 13.6 % | 63.4 % |

The sheets `w011` to `w023` end on the turn that has the number in their name, `w028` to `w041` begin on it. Places nearer than 3 % of a turn to the ends of my turns are left out (6 %), two numbers
meet there. The team has also joined the sheets to one over 30.6 turns. From turn 41 at its outer end to turn 11 at its inner end my number is right at 95.3 % of the places that have a turn near.

**Lines traced by hand.** The team has followed papyrus fibres by hand through some scrolls, but not through this one, so that test is missing here. On the four of them I have unrolled (PHerc. 139, 332, 1451 and Paris 4) such a line stays on one number of my turns over 79 to 85 % of its length,
and the number changes 25 to 39 times a metre. That is the known weakness of all my scrolls, and nothing says that this one is better.

**In 20 random windows.** The seed (2129) was written down first, then 20 windows of 5 x 5 mm were drawn at random over all turns and heights. Every line in them, about 21 a window, was followed from edge to edge
on the enlarged scan, twice, and the second pass did not know the list of the first. Together they marked 81 places, but one of them had used a wider rule than the other. So a last round decided with one rule: the 81 places
were mixed with 10 where two search programs fire, 30 random ones and 8 jumps put in on purpose, and two fresh passes judged all 129 without knowing which was which. A place counts when at least one of
these two calls it a fault. The lists were closed before the marks of the set were opened.

| 20 random windows | |
|---|---|
| line followed | 168 cm |
| jumps onto a neighbouring sheet | 28 |
| folds cut short | 8 |
| called a fault by both passes | 20 of the 36 |
| both kinds without a mark | 15 |
| random places called a fault | 0 of 30 |
| jumps put in on purpose that each pass found | 7 of 8 |
| runs off the papyrus, measured by a program | 156 |
| line in these runs | 7.5 cm |

The last two rows count where a line stays 19 um or more away from all papyrus for 0.3 mm or more.
At 19 more places a line runs on the other side of its own sheet, that is no fault by this rule, and 1 more could not be decided.
Some places will have been missed. From the two passes alone it would be 25 x 31 / 20, so about 39, but both miss the same hard places. So my number comes from the two search programs. About 26 of the listed places hold, and the programs fire at only about 4 of them, so they see about one in 6. Where they fire and nothing was listed,
about 3 more places hold. A simulation with these numbers gives about 50 jumps and cut folds on these lines, one every 3 cm or so, and 32 to 101 in nine of ten runs. It can begin below 36 because a place that only one of the two passes calls a fault (16 of the 36) counts there with one half. `by_lot.csv` has the 36 places with their coordinates in the scan. Somebody else may count a few more or less.

**The number map.** `PHerc1667_turnmap.zarr` holds the numbers of my turns as a map, also between them, in cells of 32 voxels (77 um). It has a number on 71 % of the area of the team's sheets, the rest lies where I have no turn. The numbers run from 1.0 to 42.9. Along one sheet the number stays the same
all the way round and changes by one at the seam, a line from the centre outwards. I tested it like this:

| test | result |
|---|---|
| nodes of my own turns that get the number of their own turn | 99.4 %, typical error 0.09 of a turn |
| nodes at the seam (within a hundredth of a turn) that get the number of the turn beside | 12 % |
| cells that name a turn which is not within 0.8 mm | 0.02 % |
| patches of 2 to 10 mm that I moved by one turn, on 6 of the team's sheets | 280 moved, 280 named, 279 with the right step |
| the same with patches of 1 mm | 100 moved, 13 named |
| places it named away from the moved patches that it had not named before | 0 in 18 runs |
| places it names on my own 41 turns, where it should find nothing | 3 |
| area of a published sheet that follows my turns, `w011` to `w033` | 95.5 to 99.3 % |
| the same for `w034` to `w041` | 69 to 94 % |

The first row leaves the seam out and only shows that the map was written right. The last two rows are the 19 published sheets, 989 cm2 of them lie where the map has a number. So it finds jumps from 2 mm on and misses most of 1 mm.
Where a published sheet and my turn part, sometimes it's the published sheet that jumps and sometimes it's mine. I had 40 such places judged twice, without saying which line was which: the published sheet leaves its papyrus at 6, mine at 3,
both do at 3, and at 20 neither does within 1.2 mm. At the other 8 the two passes disagree. The 6 places where mine leaves are in `known_places.csv`.

**My own tests.** They are quick and they are mine, so read them with care.

| | | what it cannot see |
|---|---|---|
| papyrus that has a turn within 77 um | 74 % | whether it is the right turn |
| neighbouring nodes of one turn that lie on two sheets, by the winding model | 0.3 % | what the winding model gets wrong, it made the count too |
| places where the next turn out is not the next sheet, by the winding model | 2.0 % | the same |
| weight of the papyrus of every turn from 3 to 41, the middle one is 1, two turns counted as one would weigh about 2 | 0.74 to 1.20 | which turn it is |

**The ink beside the team's own.** The team has published an ink map for each of its 19 sheets, made by its own model from the scan at the full 2.4 um. Mine comes from Studio at 9.6 um. I laid each of their maps onto every turn its sheet lies on: a node of my mesh takes the nearest place of the sheet within 125 um, then both maps are blurred by 0.1 mm. I used their pictures at an eighth of the size. The table has all 19 sheets, nothing is picked. A correlation of 1 would be the same map.

| sheet | on my turns | area compared | correlation | moved by 5 mm | on the next turn | Studio learned from it |
|---|---|---|---|---|---|---|
| `w011` | 11 to 12 | 19.4 cm2 | 0.42 | 0.06 | 0.20 | no |
| `w012` | 12 to 13 | 21.7 cm2 | 0.65 | 0.23 | 0.12 | no |
| `w013` | 13 to 18 | 125.3 cm2 | 0.55 | 0.14 | 0.09 | yes |
| `w018` | 18 to 23 | 163.4 cm2 | 0.57 | 0.10 | 0.06 | yes |
| `w023` | 23 to 28 | 160.7 cm2 | 0.60 | 0.14 | -0.02 | yes |
| `w028` | 27 to 28 | 40.4 cm2 | 0.69 | 0.20 | -0.05 | yes |
| `w029` | 28 to 29 | 41.7 cm2 | 0.69 | 0.18 | 0.11 | yes |
| `w030` | 29 to 30 | 38.5 cm2 | 0.62 | 0.13 | 0.13 | no |
| `w031` | 30 to 31 | 33.6 cm2 | 0.68 | 0.18 | 0.07 | yes |
| `w032` | 31 to 32 | 33.1 cm2 | 0.59 | 0.13 | -0.03 | no |
| `w033` | 32 to 33 | 28.1 cm2 | 0.64 | 0.18 | 0.02 | no |
| `w034` | 33 to 34 | 24.9 cm2 | 0.56 | 0.08 | 0.05 | no |
| `w035` | 34 to 35 | 20.5 cm2 | 0.46 | 0.07 | 0.06 | no |
| `w036` | 35 to 36 | 14.7 cm2 | 0.64 | 0.12 | 0.08 | no |
| `w037` | 36 to 37 | 13.4 cm2 | 0.63 | 0.12 | -0.03 | no |
| `w038` | 37 to 38 | 12.8 cm2 | 0.55 | 0.13 | -0.04 | no |
| `w039` | 38 to 39 | 9.1 cm2 | 0.74 | 0.30 | 0.24 | no |
| `w040` | 39 to 40 | 5.2 cm2 | 0.76 | 0.29 | -0.06 | no |
| `w041` | 40 to 41 | 2.4 cm2 | 0.59 | 0.20 | too little | no |

Over all sheets together it's 0.62 on 744 cm2 of my turns. The areas in the table add up to 809 cm2 because neighbouring sheets overlap, and its mean by area is 0.60 and 0.14, because there each sheet is taken by itself. Two controls: their map moved by 5 mm in six directions gives 0.17 on average, and laid onto the next turn further out, where it doesn't belong, 0.06 on 225 cm2. For that one the nearest place may be 0.4 mm away, with 125 um only 4.9 cm2 are left. On the small pieces at the outer end the moved map reaches up to 0.68, so they say little alone.

In plainer numbers: 49 % of the strongest tenth of my map lies in the strongest tenth of theirs, 18 % when theirs is moved. 74 % has it within 0.3 mm, 37 % when moved. So the ink is at the same places, but it isn't the same picture. In 10 windows of 1 x 2 cm drawn at random (seed 20261227) theirs is sharper, and mine has smears along the fibres on turns 20 and 24 that theirs doesn't have.

Two things weaken this test. Studio has learned from the team's labels on 6 of these sheets (w013, w018, w023, w028, w029, w031). On the other 13 it's 0.61 on 244 cm2 (their sum in the table) and 0.17 when moved, so it isn't only repeating what it was shown. It may still have taken over the way the team sees ink. What the team's model has learned from I don't know. And two models can be wrong together, on cracks for example.

**Pictures on their meshes.** I compared every picture with the scan read at the nodes of its mesh. The correlation is 0.77 in the
middle and 0.30 at the lowest. All 41 turns fit best in place, 14 of the 52 small pieces one grid point beside it, by 7 % at most.

## What did not work

- **Counting where two sheets are glued.** My first count had one turn too many from turn 18 on, because a glued joint of two papyrus sheets was counted as a turn. The new sheet lies on the old one for 1 to 2 cm there, and
  the winding model took its beginning for a turn. My own tests did not show it, the published sheets did.
- **The torn side.** The gap there begins at turn 26, and from turn 35 outwards less than half of a turn is there. On the worst eighth of the way round only 4 % of the places of the published sheets have a turn of mine within 77 um.
- **Cutting every jump.** The cut wants a way of 10 voxels across the layers. Softer steps get past it, and so do folds whose tip a turn cuts off.
- **The outermost turns.** From turn 38 on only pieces hold together.
- **Judging it by the winding model.** The model that made the count finds few of its own mistakes. The circles above come from checking
  every line of the piece, enlarged, and the cuts ask the scan alone.

## What you can do with it

- **Look around.** The [page](https://andreashad04.github.io/voluta-pherc1667/) goes from the whole strip down to single fibres. Lay the second layers over it, switch the
  doubtful places on, click a spot to get its turn, its place in the scan and a link to that view, or type a scan coordinate
  and land on the sheet there. Where two turns touch it can open the one beside it, so compare with the scan. The [second page](https://andreashad04.github.io/voluta-pherc1667/unroll/) opens the closed scroll with a slider, turn by turn.
- **Open a turn in VC3D**, or in any tool that takes a published segment. Every folder in `turns/` is a plain tifxyz on
  the 2.399 um volume 20251217075048, in full resolution coordinates. `mark.tif` beside it says for every node what stands behind it.
- **Find out where your own segment lies.** `python locate.py turns my_segment` lists the turns it lies on, so you see if it changes
  sheet on the way. `python locate.py turns 19839 2769 5630` does the same for one point, and `--csv numbers.csv` writes a winding number for every
  node. Two pieces of one sheet fit together, two sheets on top of each other differ by one.
- **Check your own segment with the number map.** Install the packages with `pip install -r requirements.txt` and unpack `PHerc1667_turnmap.zarr.zip` from the release. Then `python turnmap.py PHerc1667_turnmap.zarr my_segment` lists the turns your segment lies on and every place of 2 mm2 or more where it and my turns part. Each place ends with sure or unsure. Sure means that the mask of the map has nothing against it there, that's 78 % of the area. There the map follows the team's sheets at 97.9 % of their places, where it's unsure at 92.8 %, and at 79.4 % where both warnings of the mask fall together.
  `python turnmap.py PHerc1667_turnmap.zarr 19839 2769 5630` gives the number at a point, in the order z y x (VC3D shows x y z). `locate.py` counts the way round and `turnmap.py` the way from sheet to sheet, so the two say different numbers for one point. The map knows only my turns, so where a turn of mine has jumped, the map is wrong there too.
  A surface that runs between two of my turns is told as a patchwork, and places erased in a segment (`mask.tif`) count as well. For each of the team's 19 sheets it takes 1 to 2 seconds and up to 1.2 GB of memory, for the long one they joined out of them 12 seconds and 2.1 GB.
- **Tell me where it jumps.** Open an issue with the place, and I will mend it in the next version.

The meshes alone are in the [release](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest) as two zips, the number map beside them, the film in 4K beside them.

## Other sets of this scroll

- The Vesuvius Challenge has published 19 sheets of this scroll (`w011` to `w041`) with ink maps, and one sheet joined from them over 30.6 turns. They are what I measured my numbers against.
- [scrollturns](https://github.com/NikhilGogu/scrollturns) by NikhilGogu gives every place of the whole scroll a turn number and has the surfaces of all turns in its release. It is good for a second opinion on a place.
- [windvote](https://github.com/Polymindefinitivo/windvote) by Polymindefinitivo lays the whole scroll flat as one mesh on two processor cores, and shows ink on it.
- [pherc1667-88kev-alignment](https://github.com/cwklurks/pherc1667-88kev-alignment) by cwklurks has 20 published surfaces moved onto the papyrus of the older scan at 88 keV ([the surfaces](https://huggingface.co/datasets/connaaa/PHerc1667-88keV-surfaces)) and checks anyone can run. Take these when you work on that scan. [VesuviusScrollAlignment](https://github.com/Paul-G2/VesuviusScrollAlignment) by Paul-G2 already had a transform for it in 2024.
- [vesuvius-wraps](https://github.com/axquiles/vesuvius-wraps) by axquiles has no set of this scroll, but a tool that shows where a traced surface moves to another sheet. [sheetwalk](https://github.com/musicowololo-source/sheetwalk) by musicowololo-source has 21 other scrolls, turn by turn, with a confidence at every point.

Thank you all. Public sheets, meshes and programs are how I found out where mine goes wrong.

## Files

| path | content |
|---|---|
| `turns/PHerc1667_t002` to `t042` | one tifxyz a turn, a node every 64 voxels of the 2.399 um scan, and `mark.tif` |
| `second_layers/` | 52 smaller pieces (21 cm2) where a second layer carries the number of a turn. On the page they lie about 1.1 mm beside their place |
| `pictures/` | every turn and second layer as a picture, 38 um a pixel, papyrus with the ink over it. Row r, column c of the mesh is pixel (4c, 4r) |
| `ink/` | the ink map alone, same size |
| `turns.csv` | area, first and last plane, marks and second layers of every turn |
| `by_lot.csv` | the 36 jumps and cut folds in the 20 random windows: place in the scan, which of the last two passes calls it a fault, whether it is in this version and whether the set marks it (the nearest grid point is marked, or one within 0.15 mm) |
| `glued_strips/` | the beginning of the new sheet at the joint on turn 17: mesh with `mark.tif`, and beside it the piece as a picture and its ink map. It is only here, not in the zips |
| `joints.csv` | the 5 places that look like glued joints: turn, place on the strip and in the scan, how much papyrus, at how many heights |
| `team_sheets.csv` | the 19 published sheets beside my numbers: the turns at both ends, how many places have a turn near, share with the right number, one too low, one too high |
| `locate.py`, `centre.csv` | which turns a point or a segment lies on, and the centre line it uses for the winding number |
| `windows.csv` | the 20 random windows, also those without a fault: the plane, its edges in y and x, and how many jumps and cut folds were found in it. The numbers of the windows are those in `by_lot.csv`, where a turn is written like its mesh |
| `known_places.csv` | 42 places where a turn is wrong as far as these checks can tell: the 36 of the random windows, and 6 where a turn leaves its sheet beside a published one. Turn, place in the scan, how far the place lies from that turn in mm, what is wrong, how it was found. The places beside a published sheet were picked on that sheet, so the turn they name can be the second nearest and `locate.py` then names its neighbour first |
| `turnmap.py` | reads the number map: the number at a point, or which turns a segment lies on and where it leaves them |
| `PHerc1667_turnmap.zarr` ([release](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest), 45 MB) | the number of the turn in cells of 77 um, also between the turns |

All sheets lie upright (high z is the bottom of the scroll) and are seen from the inner side.

## Licence and credits

Scripts: MIT. Meshes, the number map and pictures: CC BY-NC 4.0, because they come from the scans of the Vesuvius Challenge.
Scan and published sheets: Vesuvius Challenge and EduceLab. Winding surface model v3: Sean Johnson and the Vesuvius Challenge team. Ink model: Priyank Aranke (Studio). The page uses OpenSeadragon.
