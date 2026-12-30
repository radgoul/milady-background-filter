# Milady background filter

Put the wavy, printed look behind every Milady on your own photo.

**[Try it in your browser](https://radgoul.github.io/milady-background-filter/)**

![A photo before and after the filter](pictures/before_after.jpg)

1. Choose a photo.
2. Move the sliders if you like. The start settings are the ones we measured in the real art.
3. Save the picture.

Your photo stays on your device. Nothing is uploaded, there is no sign-in, and it works on phones. You can also download `index.html` and use it without internet: that one file is everything.

## How it works

Three ordinary Photoshop steps. The third one was the secret:

1. **Color Halftone** with the standard settings, mixed in at about a third.
2. **A soft blur** of about 2.4 pixels.
3. **Displace** with one hidden grey picture as the map. All 22 Milady backgrounds use the same one.

This is an attempt, worked out from the finished art. Remilia has not confirmed it, and it has not been tried inside Photoshop itself.

**[Read the whole investigation](FINDINGS.md)**: how the grey picture was recovered, the numbers for all 22 backgrounds, the mistakes on the way, and what is still a guess.

## Do it in Photoshop

Work on the whole photo, before you crop it.

| Step | Menu | Settings |
|---|---|---|
| 1 | Copy the layer, then Filter, Pixelate, Color Halftone | Radius 8, channels 108, 162, 90 (leave channel 4 alone). Layer opacity 33%, then merge |
| 2 | Filter, Blur, Gaussian Blur | 2.4 pixels |
| 3 | Filter, Distort, Displace | 10 and 10, stretch to fit, repeat edge pixels. Pick the map: `hidden_map.psd` |

These numbers are for a picture of about 2000 × 2500. If you try this in real Photoshop, please open an issue and say how close it came.

## What is in here

| File | What it is |
|---|---|
| `index.html` | The finished page, all in one file |
| `src/`, `build.py` | The parts, and the script that joins them |
| `hidden_map.png`, `hidden_map.psd` | The recovered grey picture |
| `FINDINGS.md`, `evidence/` | The investigation and its measuring scripts |
| `test/` | Checks for the filter and the page |

## Rights

A fan project, not made by Remilia. The grey picture was recovered from Milady Maker art, which is under the [Viral Public License](LICENSE), so everything here is under it too: copy it, change it, share it, and keep the licence with it.

The example picture is a screenshot of [Stubtown 3D](https://radgoul.github.io/stubtown-3d/), a game by the same maker.

```
⠀  ⠀⣠⠶⠾⠟⠃⠀⠀⠀⠀⠀⠀⠈⠙⠳⣆
    ⣤ ⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⢠ ⣶⣶
⠘⠁ ⢶⢾⣯⣍⡁⠀⠀⠀⠀  ⢰ ⣨⣿⢸⠄
⣠⢾ ⣾⣿⣿⣷⠀⠀⠀⠀     ⢠ ⣿⡿⡎
⠃⢹ ⢿⣿⡟⣹⠀⠀⠀     ⠀⠘ ⣉⣑⠁
  ⠀⠙ ⣤⠔⠋
```
