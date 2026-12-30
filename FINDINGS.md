# How the Milady background filter works

Every Milady stands in front of a photo that looks printed, wavy and a bit wet. How that was done was never explained. This is the whole investigation: what we measured, how, what went wrong on the way, and what is still a guess.

**Short answer.** Three ordinary Photoshop steps:

1. **Color Halftone** with its standard settings, blended in at about a third.
2. **A soft blur** of about 2.4 pixels.
3. **Displace** at its standard 10 and 10, with one hidden grey picture as the map.

Step 3 is the secret. All 22 Milady backgrounds use the same grey picture. We got it back from the finished art.

| Claim | How sure | Why |
|---|---|---|
| It is a colour halftone | 99% | The dot grids sit at Photoshop's own standard angles |
| One grey picture bends all 22 backgrounds | 99% | It lines up with every one. Upside down it lines up with none we tried |
| That step is Displace at 10 and 10 | 95% | The size of the push fits, both directions are equal, the edges smear the same way |
| The dots are mixed in at about a third | 80% | About 34% measured. A stronger dot with more blur looks nearly the same |
| The blur is about 2.4 pixels | 70% | There is a blur. The exact number and tool are our best fit |
| The grey picture is a hand-made brush doodle | 70% | The shape of the marks. See part 6 |

The percentages are our own judgement, not a calculation. **Nobody at Remilia has confirmed any of this, and we have not run the recipe inside Photoshop itself.** We used our own copy of the three steps.

## 1. What people already knew

- KAORU of Milady x EtherRock wrote in May 2023 that Sonora Sprite made the look, and called it a colour halftone.
- A joke company video by "Team Carlon", posted on X on 3 May 2023, gave a two-step recipe: colour halftone at 33% opacity, then a box blur of 2 pixels.
- On 24 May 2023 Charlotte Fang answered another attempt: [three steps, not two](https://x.com/CharlotteFang77/status/1661427305330225152), and look at the edges.

The video turned out to be right about the 33% and close on the blur. Fang's hint was the useful one: the striped edges on the right and bottom come from the missing step.

## 2. The dots

A dot grid that repeats leaves sharp peaks when you split a picture into waves (a Fourier transform). In a clean background like Roadside, each colour has its own grid:

| Colour | Angle | Photoshop's standard angle |
|---|---|---|
| Red | 108° | 108 |
| Green | 162° | 162 |
| Blue | 90° | 90 |

The spacing between dots is 11.31 pixels. Photoshop's "max radius" of 8 gives 8 × √2 = 11.31. So radius 8, also the standard. Tennis, Casino and the rooms named after anime characters have a spacing of 14.14, which is radius 10.

## 3. The push

Up close the grid is not straight. It wobbles. The question was whether that wobble is random, or the same everywhere.

**How to measure it.** Take one dot grid and compare it with a perfect one. Where the dots are ahead or behind, the phase of the wave changes, and phase turns directly into pixels. Every colour has two grid directions, so there are six such readings at each spot.

**What came out.** All six readings agree if every dot moved **the same distance sideways as down**. That is what Displace does when the map is grey, because it reads one colour channel for sideways and another for down, and in a grey picture those are equal.

**How far.** From end to end the push covers about 26 pixels. Displace at 10 with a map from pure black to pure white covers 25.5. Again the standard setting.

We averaged the push over four backgrounds with the cleanest dots (Roadside, Bjork, Streets, Harajuku). Turned into grey, it is this:

<img src="hidden_map.png" width="320" alt="Blurry grey blobs, a dark star shape low on the left, and two thin scratches">

You can find the long scratch in a real Milady: look for a short line of smeared dots at the upper right.

## 4. Is it really the same picture everywhere?

The test: use the map to push the dots of *another* background back. If it is the wrong map, you get mush. If it is the right one, the grid becomes straight and its peaks get sharper.

On Roadside the red peak goes from 456 to 1,998 times the background noise. With the same map upside down it falls to 201.

Most backgrounds passed at once. Seven did not, and we first wrote down three of them (Chiyo, Nagano, Sunrise) as unsolved.

### The mistake

We had assumed the filter was put on a finished 2000 × 2500 picture. Two clues said otherwise:

- In Hikari, Misato, Puripurin and Lain the map seemed to be slid about 550 pixels sideways, and matched only in part.
- In Sunrise, Bushland and others the grid was not square any more. Red sat at 11° instead of 18°.

Both have the same cause. **The filter was put on the whole wide photo. Only after that was it cropped or squeezed into the Milady shape.** Displace had stretched the map over the wide photo too ("stretch to fit").

So we let the map be as wide as it liked, and looked for the best fit:

| Background | Dot radius | Fit (1 is perfect) | Shape when it was filtered |
|---|---|---|---|
| Streets | 8 | 0.985 | Milady shape, 4:5 |
| Roadside | 8 | 0.983 | 4:5 |
| Bjork | 8 | 0.973 | 4:5 |
| Harajuku | 8 | 0.925 | 4:5 |
| Tennis | 10 | 0.984 | 4:5 |
| Haruhi | 10 | 0.976 | 4:5 |
| Casino | 10 | 0.972 | 4:5 |
| Train | 8 | 0.905 | 4:5, then enlarged about 3% |
| XP | 8 | 0.828 | 4:5, then enlarged about 3% |
| Chiyo | 10 | 0.985 | 1.49 : 1, then cropped |
| Lain | 10 | 0.980 | 1.18 : 1, then cropped |
| Misato | 10 | 0.978 | 1.34 : 1, then cropped |
| Hikari | 10 | 0.977 | 1.34 : 1, then cropped |
| Puripurin | 10 | 0.976 | 1.34 : 1, then cropped |
| Nagano | 8 | 0.824 | 1.32 : 1, then made smaller and cropped |

A map that does not belong scores about 0.2 to 0.45 in the same test.

The other seven were squeezed. There we worked out the photo's own size from the squashed grid, took the push out, and measured how sharp the grid became. Noise scores about 4.

| Background | Sharpness | Same test, map upside down | Photo size when it was filtered |
|---|---|---|---|
| Sunset | 90 | not run | about 1538 × 1153, 4:3 |
| Sunrise | 79 | 4 | about 1086 × 814, 4:3 |
| Bushland | 77 | 4 | about 1538 × 1153, 4:3 |
| Mountain | 76 | not run | about 1538 × 1153, 4:3 |
| Sonora | 74 | not run | about 1538 × 1153, 4:3 |
| Clouds | 49 | 4 | about 1538 × 1131 |
| Yashima | 38 | 3 | about 1923 × 1663 |

We did not tell this test which radius to use. For all seven it picked 8, the standard one, by itself. In Clouds and Yashima one of the four grid directions could not be found, so those two rest on three.

![Wobbly dots on the left, a straight grid on the right, for Sunrise and Hikari](pictures/straight_grid.jpg)

## 5. Strength and blur

These are harder, because a strong dot with much blur looks almost like a weak dot with little blur. For one background we had the photo without the filter. We ran our steps on it and looked for the mix that comes closest to the real one. The best fit was about 34% dots with a blur of 2.4 pixels.

As a check on the whole recipe we rebuilt the dots of Roadside from scratch. With all three steps they match the real ones at 0.92. Leave out the push and it drops to about zero.

## 6. What is the grey picture?

Nobody has shown the original, so this part is a reading of the evidence.

**It was stretched.** Almost every soft blob is taller than wide. Two separate measurements gave 1.4 to 1.5 times, and 1.2 to 1.35 times. A round brush makes round marks. So the drawing was probably square or a little wide, and Displace stretched it to fit.

![The same picture at different widths: around square to 4:3 the blobs turn into round dabs](pictures/unstretched.png)

**It looks painted.** There are separate dabs, chains of dabs and overlapping strokes. Small marks have narrow soft edges and big marks have wide ones, as with a soft brush at different sizes. One blur over a finished picture would give every mark the same edge.

**The two thin lines came last.** They stay crisp where they cross the soft marks, and they are made of small hard dabs.

![The two thin lines, enlarged](pictures/thin_lines.png)

So: most likely a quick doodle with a soft round brush, plus two strokes with a small hard one. A second look by another AI model, which was asked to judge the picture before reading our facts, came to the same answer. The dark star is probably just strokes that overlap.

Less likely: a blurred photo, or a ready-made displacement map. We did not compare it with the maps that come with Photoshop.

## 7. Still open

- Who drew the grey picture, and when.
- The original file. Displace only reads .psd files, so it was one, perhaps with a name like "map" or "displace".
- Whether these exact numbers give the same result in real Photoshop. If you have it, please try and open an issue: put `hidden_map.png` in a .psd and follow the three steps.
- Which tool made the blur.

**The recovered map has limits.** It is a little softer than the original, details under about 10 pixels are lost, and the faint grid you see when you zoom in is a leftover of the measuring.

## 8. Try it yourself

- `index.html` runs the three steps on your own photo. It gives the same picture as our tested Python version to within 0.43 of 255 levels on average (`test/match.py`).
- `src/filter.js` is the filter: about 60 lines.
- `evidence/` has the measuring scripts in order. They need Python with numpy and Pillow, and the 22 background layers as `evidence/traits/Background - NAME.png`. Those layers are not included.

| Script | What it does |
|---|---|
| `1_first_map.py`, `2_better_map.py` | Measure the push in four backgrounds and turn it into a map |
| `3_undo_the_push.py` | Part 4: push the dots back, with the upside-down control |
| `4_place_the_map.py` | Finds where the map sits, at what size, mirrored or not |
| `5_wide_photos.py`, `6_fine_tune.py` | The cropped wide photos |
| `7_faint_dots.py`, `8_squeezed_photos.py` | The squeezed photos |
| `9_the_grey_picture.py` | Measures the marks in the grey picture |

Worked out by radgoul with Claude, an AI by Anthropic, on 29 and 30 December 2026.
