# Notes on VOLUTA PHerc. 1667

21% of the papyrus is on none of my turns (25 to 28% without the new ground of version 1.1), and in places a turn jumps to the sheet next to it. The marks show only a part of that, so look at the scan before you build on a spot.

The [README](README.md) is the short version, [METHOD.md](METHOD.md) says how my scrolls are made. A plane is a z in voxels of the 2.399 µm scan 20251217075048, a place is z, y, x.

![Turns 29 to 14 laid flat, below the scan at the glued joint](figures/first.jpg)

*Above: 74 cm of the strip, turns 29 to 14, with the output of the ink model. The gold bars are places that may be glued joints. Below: the scan at the framed one, the new sheet in green, the old one in orange. Black gaps and missing dots are holes.*

[![The strip, doubtful places in colour](figures/strip.jpg)](https://andreashad04.github.io/voluta-pherc1667/)

*The strip in 3 rows, from the outermost turn (top left) to the core (bottom right), and 7.6 cm of it from near. The colours are those of the marks below. A place without colour can be wrong too.*

[![The closed scroll rolls open, the film](figures/film.jpg)](https://andreashad04.github.io/voluta-pherc1667/film/)

*The closed scroll rolls open in 40 seconds ([in 4K](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest/download/pherc1667_film_4k.mp4)). The colours, the light and the table are added. It was made before I opened the creases.*

## What it holds

| | |
|---|---|
| turns | 41, from 2 to 42, counted from the core |
| area | 1,023 cm², or 977 cm² when only squares with all four corners count |
| height | 8.4 cm, planes 1,987 to 36,818, a high z is the bottom of the scroll. Laid flat the turns are 6.7 to 9.6 cm high, because the sheets are bent |
| length | 1.6 m side by side, 1.8 m on the strip with the gaps between the turns |
| holes | with its own length and flat height for every turn it would be 1,422 cm², so 28% of that is holes |
| smaller pieces | 45 in `second_layers/` with 9.1 cm² |

Of turn 1 only a scrap held together, so the first one here is turn 2. From 11 to 41 my numbers are the ones in the names of the team's sheets. You see every turn upright from the written side, with its outer end on the left.

## Where it's bad

### The core is crushed

Between planes 6,500 and 9,000 the core is pressed flat, and turns 4 to 14 break into small pieces. 25% of these turns is missing there. Turn 2 has only 27% there, turn 3 has 52%.

The table says how much of each turn is there, in percent of a whole turn. In brackets is the part that came back out of `second_layers/` when I opened the creases.

| turn | 6,000 to 6,500 | 6,500 to 7,000 | 7,000 to 7,500 | 7,500 to 8,000 | 8,000 to 8,500 | 8,500 to 9,000 | 9,000 to 9,500 |
|---|---|---|---|---|---|---|---|
| 2 | 21 | 32 | 32 | 34 | 8 | 26 | 34 |
| 3 | 80 | 74 | 55 | 31 | 51 | 48 | 72 |
| 4 | 91 | 95 | 51 | 16 (2) | 37 (22) | 84 (54) | 98 (5) |
| 5 | 118 (10) | 119 (17) | 60 (1) | 50 (8) | 85 (44) | 106 (66) | 118 (20) |
| 6 | 114 | 90 | 68 (20) | 90 (55) | 107 (70) | 92 (59) | 100 (9) |
| 7 | 117 | 64 (4) | 60 (50) | 78 (75) | 93 (80) | 110 (65) | 103 (4) |
| 8 | 123 | 93 (1) | 60 (22) | 39 (28) | 64 (53) | 66 (47) | 82 (12) |
| 9 | 103 (2) | 78 (30) | 67 (46) | 52 (49) | 86 (84) | 52 (28) | 94 (4) |
| 10 | 112 (21) | 102 (44) | 94 (86) | 74 (71) | 78 (56) | 84 (13) | 106 |
| 11 | 113 | 59 | 62 (33) | 103 (94) | 101 (94) | 54 (14) | 100 |
| 12 | 109 | 69 (3) | 89 (59) | 96 (88) | 62 (51) | 78 (12) | 107 |
| 13 | 100 (4) | 102 (37) | 92 (66) | 96 (89) | 81 (68) | 69 (19) | 98 (1) |
| 14 | 100 (15) | 89 (36) | 46 (29) | 38 (30) | 56 (29) | 76 (14) | 88 (2) |
| 15 | 136 | 122 | 113 | 108 | 119 | 109 | 118 |

More than 100 means that the turn is longer there than in the middle of the scroll. A smaller crushed band lies between planes 25,000 and 26,500. Turn 12 has 47% there and turn 13 has 64%. `core_by_height.csv` has turns 2 to 16 at every height.

### Creases

Where the sheet is creased or crushed, some of it has no grid points. When a turn is laid flat, the two sides of such a gap get pushed together. The papyrus between them is hidden then, and the height on the picture is too short.

A second step moves the two sides apart by whole grid steps until the gap is as wide as in the scan. Pieces of `second_layers/` that fit went into these gaps, 11.9 cm² in all. No grid point changed its place in the scan.

After that some neighbours in the grid were more than 8 grid steps apart in the scan. I took 77 of the 4.4 million points out there, so that no two neighbours in the grid are more than 1.23 mm apart. 1,005 squares still have an edge over 0.6 mm, and all of them touch a mark.

The gaps were up to 4.9 mm high in the crushed core. In the smaller band they were up to 1.5 mm. On turns 22 to 36 they were 1 to 2.7 mm, mostly between planes 26,400 and 30,000.

The grid is still too short in 1,054 places, by half a millimetre or more each and 4.9 cm² in all. `creases.csv` lists the 13 of them that are at least 2 mm wide and 1 mm deep, 0.8 cm² together. 9 of them lie on turns 29 to 40.

At 9 of the 13 there's a hole of 4 to 19 mm between the two sides, and it's drawn too narrow. I can't tell whether papyrus is folded away there or gone. If you measure across one of these places, use the scan coordinates.

The pictures were read anew from the scan along the opened creases, 0.1% of the area.

### What `second_layers/` holds

These 45 pieces have the number of a turn but stay outside of it. Most of their area isn't a real second layer: 62% lies where the turn has nothing. So a part of the missing papyrus is in here. 7 crumbs with fewer than a dozen full squares are left out.

| why it stays outside | area |
|---|---|
| it lies on the sheet of the turn before or after | 5.5 cm² |
| the turn has papyrus there already | 2.1 cm² |
| it touches no other piece of the turn | 1.6 cm² |

At 72% of the places where a sheet of the team tells, their number is right. For the pieces that went back it's 86%, for the rest of my turns 95%. On the page they lie about 0.6 mm beside their true place. `locate.py second_layers` leaves out the letter of a piece, so `t013b` comes out as `t013`.

### The filled turns

`PHerc1667_turns_filled.zip` has the turns with grid points 77 µm apart. Where a turn had a hole, a program guessed the sheet from the turns beside it, asked two winding models for the number and moved each point onto papyrus of the scan. Small holes, 8.9 cm² together, got a smooth surface from rim to rim. Where the scan has no papyrus the hole stays. That's 91.4 cm² of new ground, and it has mark 5.

I tested it on the strip the team traced by hand (segment 20260612121456-w011), at places I had set aside before I started. A place counts when a turn lies within 77 µm of it.

| | before | filled |
|---|---|---|
| both ends of 5 mm on one sheet (29,875 pieces) | 79.7% | 88.0% |
| the same where both ends lie on papyrus (21,781 pieces) | 84.7% | 92.1% |
| two sheets apart where the strip is two apart (11,094 pairs) | 85.2% | 92.4% |
| on another sheet, pieces and pairs | 4.0% and 3.9% | 4.3% and 4.1% |
| papyrus without a turn within 77 µm (16 planes) | 26.1% | 20.7% |
| papyrus without a turn within 50 µm (16 planes) | 42.3% | 37.7% |

Of 40 random new places, held against the scan, 4 are wrong: 2 hang in air, 1 lies on the sheet of the next turn and 1 is tangled. 6 more can't be told. I mended my count once along that strip, so it's no clean test of the numbers themselves.

`runs.tif` tells where the numbers are safest. I ran another open program, [vesuvius-pipeline](https://github.com/daviddemeij/vesuvius-pipeline), over the whole scroll six times with different winding models and windows. `runs.tif` counts how many of the six keep the same steps between the sheets round a point (0 to 6, 255 where I didn't ask). On the strip all six agree at 70% of the pieces that lie on papyrus. There 98% are right, elsewhere 86 to 89%, depending on how I count.

The ink maps, the pictures and the page show the turns before the filling.

### The four marks

| `mark.tif` | what it means | area of the turns |
|---|---|---|
| 1 | papyrus is near | 86.9% |
| 2, violet | over a hole, the papyrus on both sides has this number | 1.7% |
| 3, yellow | stretched more than 1.5 times | 1.3% |
| 4, orange | the number may be wrong | 10.1% |

Mark 1 doesn't say that the point lies on papyrus. On 16 planes 96% of these points have papyrus within 38 µm and 80% within 19 µm. Papyrus is a grey value above 82 of 255 there. 6% of the points lie in runs of 0.3 mm or more that stay beside all papyrus.

Beside the team's sheets my number is right at 96% of the points with mark 1 and at 87% with mark 4. When every sheet counts the same it's 91% and 79%. So leaving out the marks helps only a little, and most of what is orange has the right number.

Mark 4 lies where the winding model contradicts the number, beside a cut, and where the surface slants across the layers. It also lies on every piece that came back and on the whole of turn 2. And it lies on patches of 1 mm² and more where another unrolling of this scroll has another number.

The scroll was scanned in a case, and the scan is cut out along it. My outer turns ran on the smooth wall of that case in places, or past the edge where the scan holds nothing. I took these points out, 15.0 cm² on turns 28 to 42, 11.9 of them on the wall. On turn 40 it was 21% of the turn.

### By height

| planes | papyrus without a turn | a turn is near a team sheet | right number there | one too low | one too high |
|---|---|---|---|---|---|
| 1,000 to 4,700 | 16% | 66% | 93% | 2% | 4% |
| 4,700 to 8,400 | 32% | 85% | 95% | 2% | 3% |
| 8,400 to 12,100 | 26% | 83% | 95% | 2% | 2% |
| 12,100 to 15,800 | 25% | 65% | 96% | 2% | 2% |
| 15,800 to 19,500 | 20% | 66% | 97% | 1% | 1% |
| 19,500 to 23,200 | 25% | 73% | 96% | 2% | 2% |
| 23,200 to 26,900 | 24% | 75% | 96% | 2% | 2% |
| 26,900 to 30,600 | 32% | 73% | 92% | 3% | 5% |
| 30,600 to 34,300 | 31% | 70% | 94% | 2% | 4% |
| 34,300 to 38,000 | 32% | 48% | 90% | 3% | 4% |

The papyrus was measured on 16 planes, one drawn at random in every sixteenth of the height, and 28% of it has no turn. It's 19 to 29% between planes 9,300 and 24,500, 30 to 35% from plane 27,700 down and 38% at plane 7,955 in the crushed band. On 16 other planes it's 25.2%, so I say 25 to 28%. The wall of the case is as bright as papyrus, so the outermost 0.15 mm of the scan don't count. A missed sheet that touches one of mine counts as found, so it can be more.

How much is missing depends on the rule. Papyrus counts as found when a turn lies within 77 µm. From one turn to the next there are 67 µm of papyrus in the plane. That's the middle value, nine places in ten have less than 125. So 77 µm is about one turn's worth. With 50 µm 42 to 44% is missing, with 38 µm 56 to 57%. A part of the rest is chance, because sheets lie close together: when I move all turns a quarter round the centre, 62 to 63% is missing by the 77 µm rule and 73 to 74% by the 50 µm rule.

Further out the numbers are weakest on turns 37 to 41 between planes 8,900 and 22,900. Only 12% of the team's points have a turn of mine near there, and 68% of those have the right number.

### Turns 2 to 10

The team's sheets don't reach these turns (98 cm²). Two other unrollings do. They use the same winding model as I do, so they can't prove a number. The table says at how many places the step from my number to theirs stays the same.

| turns | same step as scrollturns | same number as Forrest's |
|---|---|---|
| 2 | 70% | 35% |
| 3 | 85% | 78% |
| 4 to 10 | 89 to 94% | 95 to 98% |
| 11 to 29 |  | 96 to 99% |
| 30 to 42 |  | 75 to 97% |

Turn 2 is the weakest. Between planes 9,500 and 15,000 scrollturns has another step at 85% of the places, and Forrest has another number at 85%. So I'm probably on the wrong sheet there, and all of turn 2 has mark 4.

At the top of the scroll, up to plane 6,300, turns 3 to 6 are longer on my grid than further down. It's 0.2 to 1.0 times the step from one turn to the next, and I can't explain it. Measured in the scan it's 0.1 to 0.7, and 0.3 to 0.8 on turns 7 to 14. Both other unrollings keep my numbers there at 76 to 98% of the places.

## How I tested it

### The team's 19 sheets

The Vesuvius Challenge has published 19 sheets of this scroll, each one piece of papyrus, 1,332 cm² by their meshes. They showed me that my first count was one too high from turn 18 on. I took that turn out, so they don't test the numbers any more.

63% of their points have the right turn within 38 µm, measured straight to the surface. When I turn the sheets by a quarter as a control it's 1.3%. Where a turn of mine lies within 77 µm its number is right at 95%, one too low at 2% and one too high at 3%. Places close to the ends of a turn are left out, two numbers meet there.

| sheet | on my turns | a turn is near | right number | right turn within 38 µm | ink, correlation | ink moved by 5 mm |
|---|---|---|---|---|---|---|
| `w011` | 11 to 12 | 88% | 96% | 74% | 0.59 | 0.06 |
| `w012` | 12 to 13 | 89% | 96% | 79% | 0.78 | 0.23 |
| `w013` | 13 to 18 | 85% | 98% | 79% | 0.84 | 0.18 |
| `w018` | 18 to 23 | 86% | 98% | 80% | 0.89 | 0.14 |
| `w023` | 23 to 28 | 84% | 98% | 76% | 0.84 | 0.15 |
| `w028` | 27 to 28 | 87% | 95% | 75% | 0.83 | 0.17 |
| `w029` | 28 to 29 | 86% | 95% | 75% | 0.84 | 0.18 |
| `w030` | 29 to 30 | 80% | 94% | 68% | 0.83 | 0.15 |
| `w031` | 30 to 31 | 77% | 92% | 66% | 0.85 | 0.18 |
| `w032` | 31 to 32 | 72% | 93% | 61% | 0.81 | 0.13 |
| `w033` | 32 to 33 | 69% | 94% | 60% | 0.82 | 0.16 |
| `w034` | 33 to 34 | 64% | 89% | 52% | 0.80 | 0.09 |
| `w035` | 34 to 35 | 55% | 80% | 38% | 0.77 | 0.12 |
| `w036` | 35 to 36 | 41% | 82% | 30% | 0.84 | 0.12 |
| `w037` | 36 to 37 | 41% | 81% | 29% | 0.81 | 0.15 |
| `w038` | 37 to 38 | 33% | 83% | 24% | 0.70 | 0.12 |
| `w039` | 38 to 39 | 26% | 81% | 18% | 0.85 | 0.28 |
| `w040` | 39 to 40 | 19% | 82% | 14% | 0.87 | 0.28 |
| `w041` | 40 to 41 | 12% | 63% | 6% | 0.77 | 0.05 |

From `w035` outwards only 24% have the right turn, on the sheets inside of it 74%.

`team_other_number.csv` lists the 276 areas of 1 mm² and more where a sheet of the team lies on my turn and has another number, 7.2 cm² together. The largest is on turn 37, row 411, column 178. They have no mark of their own, or the marks would be tested with the sheets that made them. All spots within 77 µm together are about 50 cm² of the team's sheets, that's the 5% from above. For the ten largest I weighed the papyrus up to the disputed sheet: the team is right at four, my turns at three (there two sheets of the team lie on one papyrus), and three stay open. Three of the four are one place, turns 34 to 37 between planes 29,500 and 32,000 on one side of the scroll, where my numbers are probably one too high. It's in `known_places.csv`.

### 20 random windows

The seed (2129) was written down first, then 20 windows of 5 x 5 mm were drawn over all turns and heights. Every line in them was followed on the enlarged scan, [METHOD.md](METHOD.md) says how. It was done twice, the second time without the list of the first.

Then 129 places were judged twice more, each time from the start: the 81 from before, 10 from search programs, 30 random ones and 8 jumps put in on purpose. A fault is a place that at least one of these two calls one.

| turns | line | faults | one every |
|---|---|---|---|
| 2 to 10 | 25.9 cm | 12 | 2.2 cm |
| 11 to 29 | 97.6 cm | 17 | 5.7 cm |
| 30 to 42 | 45.8 cm | 7 | 6.5 cm |
| all | 169.3 cm | 36 | 4.7 cm |

So a turn jumps every 2.2 cm on turns 2 to 10 and every 6.0 cm further out. If a fault could fall on every centimetre of line with the same chance, that many on turns 2 to 10 would come about once in 180 draws. 28 are jumps to another sheet and 8 are folds cut short. Both passes agree on 20, and 14 have no mark. No random place was called a fault, and each pass found 7 of the 8 planted jumps.

Some faults were missed. A simulation gives about 50 jumps and cut folds on these lines, one every 3 cm or so, and 32 to 101 in nine of ten runs. In a run a place counts with a chance of 95% when both of the later calls say fault, and of 50% when one does. So a run can end below the 36. The search programs hit only one in 6 of the listed faults, so the 3 new ones they found stand for about 19 that were missed. The lines were followed before the creases were opened, their grid points are the same ones. The cm in the table are measured from the meshes, the count itself had 168 cm.

The README shows one of these faults (turn 24, plane 26,970) and a piece of turn 25 (plane 16,653).

### Two other unrollings

[Forrest](https://dl.ash2txt.org/community-uploads/forrest/volcomp/PHerc1667/segments/max-unroll-20261227/) unrolled this scroll too, and that README gives 852 cm² as trusted and 234 as most likely. Where that surface and mine meet (1,009 cm²) the number is the same on 96.3% of the area. Both use the same winding model, and two programs that read one model can make the same mistake at the same place. So this shows that the counting is stable and not that it's right. `where_two_part.csv` lists the 424 areas of 1 mm² and more where they part, 13 cm² together, and all of them have mark 4. It also says which number the team's sheets have there: at least 8 of their points have to speak for it, and more than three times as many as for the other one. Another 24 cm² are smaller spots that aren't listed.

The team's sheets agree with my number on 2.2 cm² of these areas and with Forrest's on 1.4 cm². On 9.5 cm² they can't tell.

[scrollturns](https://github.com/NikhilGogu/scrollturns) by NikhilGogu has more area than mine, 1,158 cm². Its page gives 63% for the right turn within 38 µm on the same sheets, measured in its own way. Its [page on other rolls](https://github.com/NikhilGogu/scrollturns/blob/main/evaluation/OTHER_ROLLS.md) says that "a second layer lies on the sheet at all heights" where its count has one turn too many, at `w017`. As I read it that's the place of my glued joint, and the best support for it that doesn't come from me. Thank you.

### The number map

`PHerc1667_turnmap.zarr` has my numbers in cells of 77 µm, also between the turns. It covers 71% of the area of the team's sheets. It was made before the creases were opened, so it doesn't know the pieces that came back.

| test | result |
|---|---|
| grid points of my turns that get their own number | 99.4% of those that have a number on the map, 96.9% of all |
| patches of 2 to 10 mm that I moved by one turn | 279 of 280 found with the right step |
| the same with patches of 1 mm | 13 of 100 found |
| part of a team sheet that follows my turns, `w011` to `w033` | 95.5 to 99.3% |
| the same for `w034` to `w041` | 69 to 94% |

Unpack it from the [release](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest), then `python turnmap.py PHerc1667_turnmap.zarr my_segment` lists every place of 2 mm² or more where your segment and my turns part. `python turnmap.py PHerc1667_turnmap.zarr 19839 2769 5630` tells the number at one place (z y x). It can be mine that's wrong. I had 40 such places on the team's sheets judged twice: the sheet leaves its papyrus at 6, mine at 3, both at 3 and neither at 20. At 8 the two passes disagree.

Where the map says sure it follows the team's sheets at 97.9% of their places, where it's unsure at 92.8%. The numbers in its files are stored times `scale`, and `cell` is in voxels. `locate.py` counts the way round and `turnmap.py` the way from sheet to sheet, so they give different fractions for one point.

### The ink

The ink comes from [ink_canonical_2um](https://huggingface.co/scrollprize/ink_canonical_2um), the ink model of the Vesuvius Challenge. It read 62 layers of the 2.4 µm scan around every turn and every piece.

The team has read its own sheets with the same kind of model. Laid on my turns, its maps and mine have a correlation of 0.85 on 745 cm². It's 0.18 when I move theirs by 5 mm and 0.08 on the next turn, where it doesn't belong. So my turns lie in the right layer there. It's no second opinion on the ink.

[Studio](https://huggingface.co/paranke/vesuvius-studio-multiscroll-cpt-20261023) by Priyank Aranke is a different public model. On the same turns, read at 9.6 µm, its ink has a correlation of 0.66 with this one, and 0.19 when I move it by 5 mm. Both can be wrong at the same place, on cracks for example.

The ink comes from a model. Every place with papyrus on the turns has an ink value.

The pictures show the model's output as it is, `PHerc1667_ink.zip` in the release has it at 9.6 µm a pixel.

In 89 fields the ink is dark all over, more than half of a circle of 5 mm. That's 5% of the area, and I can hardly make out a letter there. Studio's map is dark at the same places, 51% of it inside these fields and 7% outside, so something in the scan causes it. Smeared ink or a second layer pressed on it could look like that, I don't know which. `ink_dark_fields.csv` lists them. Leave them out if you train on the ink.

To read the ink yourself: the folders have the usual orientation of a segment, so in `vc_render_tifxyz` the layers run away from the core and with `--flip-normals` towards the reader. With [KALAMOS](https://github.com/AndreasHad04/kalamos) it's one line, `python -m kalamos turns/PHerc1667_t019 SCAN.zarr/2 ink.tif --shrink 4 --net S`. On turns 19 and 36 its ink and mine have a correlation of 0.73 and 0.76, and 0.25 at most when I move one by 5 mm.

`ink_places.csv` lists 5 windows of 24 x 24 mm where rows of ink stand out. The rhythm of rows is 6.9 to 8.5 times the average there and at most 3.6 when I turn the window by a quarter. Out of all windows turned like that only one in twenty is over 4.6.

![A plane of the scan with the turns drawn in, jumps circled](figures/plane.jpg)

*Plane 20,162, right with the turns drawn in, and 5.4 mm of it from near. In the 11 circles a line cuts off a fold (4), steps to another strand (2) or runs beside the papyrus (5), and only 1 has a mark.*

## The glued joint

On turn 17 the scan holds 1.7 times the papyrus of the turns around it. The new sheet begins with a free edge on the outer side of the old one, and for 15 to 18 mm both lie on each other. That was counted at five planes from 9,365 to 18,229, all in the upper half of the scroll. The picture is plane 20,242, a little below the middle. Further down I can't tell where the old sheet ends. It looks like two papyrus sheets that are glued together.

Which sheet lies on top I can't tell yet. When I follow the layers in the scan, the sheet from outside runs into the layer on the core side at 17 of 23 planes. That would be left over right, as in most Greek rolls. But following a single sheet that way slips by about one sheet in 5 mm, so that's no proof. I'd be glad if a papyrologist had a look.

![The glued joint in one plane of the scan](figures/joint.jpg)

*Plane 20,242: the scan alone, then with the lines as dots, right the framed piece from near. Orange is the old sheet, green the new one, blue the next turn out and grey the next turn in.*

`glued_strips/PHerc1667_t017_strip` is the beginning of the new sheet, 11.0 cm². Take it as a hint and not as a surface: in the middle it lies 188 µm from turn 17, which is more than a sheet, and its width goes from 2 to 25 mm. The zips don't have it.

Three more places have more papyrus than one sheet. They were found by weight and not followed through the scan. All four lie on one side of the scroll, within a fifth of the way round. By chance that happens about once in 30 times, so some of them may be sheets pressed together there and no joints.

| joint | on turn | place on the strip | papyrus against the turns around it | at how many heights | how sure |
|---|---|---|---|---|---|
| 1 | 23 | 118.0 to 119.3 cm | 1.79 times | 7 of 8 | by weight only |
| 2 | 20 | 132.8 to 134.2 cm | 1.85 times | 8 of 8 | by weight only |
| 3 | 17 | 144.8 to 146.4 cm | 1.7 times | 6 of 8 | followed in the scan |
| 4 | 9 | 168.5 to 169.4 cm | 1.85 times | 7 of 8 | by weight only |

Weighed again on 16 other planes they have 1.6 to 2.0 times a usual sheet. A fifth place, on turn 35, had only 0.9 to 1.2 times there, so I took it off the list. Another program weighed the papyrus between every turn and the next one on 95 planes. The four pairs with the most double papyrus begin at turns 9, 17, 20 and 23, and that's exactly where these places are. The team's sheets run through turns 17, 20 and 23 and keep my numbers there, so no turn is missing at these three. The places count from the left end of the strip, like the page does. `joints.csv` has them in the scan and in the mesh too.

## Where the surface lies in the sheet

At 14,550 places where a sheet stands alone, the surface lies 24 µm (10 voxels) from the middle of the sheet towards the core. That's the middle value, four fifths lie between 14 µm on the outer side and 58 µm on the inner side. A sheet is about 48 µm thick there, so it's close to the written side. The team's surfaces lie 14 µm from the middle. If you read layers around a turn, start from there.

## How it was made

[METHOD.md](METHOD.md) has the steps, this belongs to this scroll only:

- The cut wants a way of 10 voxels across the layers, softer steps get past it. Steps of more than 1.23 mm from one grid point to the next were cut as well, 8 of them.
- It ran on one graphics card for about 4.5 hours: 2.0 for the winding model, 14 minutes for the count, the rest for cuts, ink and pictures.
- The code follows under MIT in January 2027.

## Others on this scroll

Besides the team, Forrest and NikhilGogu:

- [windvote](https://github.com/Polymindefinitivo/windvote) by Polymindefinitivo lays the whole scroll flat as one mesh.
- [pherc1667-88kev-alignment](https://github.com/cwklurks/pherc1667-88kev-alignment) by cwklurks has the team's surfaces on the older scan ([surfaces](https://huggingface.co/datasets/connaaa/PHerc1667-88keV-surfaces)). [VesuviusScrollAlignment](https://github.com/Paul-G2/VesuviusScrollAlignment) by Paul-G2 has a transform for it.
- [vesuvius-wraps](https://github.com/axquiles/vesuvius-wraps) by axquiles shows where a traced surface moves to another sheet. [sheetwalk](https://github.com/musicowololo-source/sheetwalk) by musicowololo-source has other scrolls turn by turn.

Thank you all, your sheets and programs showed me where mine goes wrong.

## Files

| path | content |
|---|---|
| `turns/` | one tifxyz a turn, a point every 64 voxels, and `mark.tif`. In VC3D: File, Stores, Import from Folder |
| `second_layers/` | the 45 pieces that stay outside, `t013b` has the number of turn 13 |
| `pictures/`, `ink/` | every turn and piece as a picture with ink, and the ink alone. Row r, column c of the mesh is pixel (4c, 4r) |
| `glued_strips/` | the beginning of the new sheet at the joint, as mesh and picture |
| `turns.csv` | area, planes and marks of every turn |
| `core_by_height.csv` | turns 2 to 16 in steps of 500 planes: percent of a whole turn that is there, percent that came back, percent in `second_layers/` |
| `by_height.csv` | the table by height, with the planes that were measured |
| `creases.csv` | places where the grid is still too short: `turn`, `missing_in` (height or length), `wide_mm` (how long the place is), `hidden_mm` and `hidden_mm_most` (what's missing between its sides, in the middle and at most), `hidden_cm2`, `hole_mm` (how far the two sides are apart on the grid, with no point between them), one side in the scan (`z`, `y`, `x`) and in the mesh (`row`, `column`), the other side with a 2 behind the name |
| `team_other_number.csv` | areas where a sheet of the team has another number: `number_here`, `number_of_team`, area, a point in the middle, planes, rows and columns, and the share with mark 1 |
| `where_two_part.csv` | areas where Forrest's unrolling has another number: `number_here`, `number_there`, area, a point in the middle, planes, rows and columns, and how many points of the team's sheets speak for each number |
| `windows.csv` | the random windows: plane, edges, faults, and cm of line on the three groups of turns |
| `by_lot.csv` | the 36 faults in them with place, row and column. `found_in_pass` is the pass that calls it a fault, `marked` says if a mark lies within 0.15 mm |
| `known_places.csv` | 42 places where a turn is wrong: these faults and 6 beside a team sheet. `mm_from_turn` is how far the place lies from the turn |
| `joints.csv` | the 4 places that may be glued joints |
| `ink_places.csv` | windows where rows of ink stand out, with the middle in the mesh and in the scan |
| `ink_dark_fields.csv` | fields where the ink is dark all over, with size and the dark share of both ink maps |
| `team_sheets.csv` | the team's sheets beside my numbers. Places are every third row and column of their meshes |
| `locate.py`, `centre.csv` | which turns a segment lies on (`python locate.py turns my_segment`) or a point (`python locate.py turns 19839 2769 5630`), and the centre line it uses, which a program of mine found in the scan |
| `turnmap.py` | reads the number map from the [release](https://github.com/AndreasHad04/voluta-pherc1667/releases/latest) |

## Licence and credits

Scripts are MIT. Meshes, the number map and pictures are CC BY-NC 4.0, because they come from the scans of the Vesuvius Challenge.
Scan and published sheets: Vesuvius Challenge and EduceLab. Winding model v3: Sean Johnson and the team. Ink model: Vesuvius Challenge (ink_canonical_2um, MIT). Viewer: OpenSeadragon.

This work was supported by computing time awarded on the Aphroditi infrastructure of the High Performance Computing and AI Facility of The Cyprus Institute under project ID 423.
