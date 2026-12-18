# Night Shift Operator: Retro-Futuristic Mission Patch

[![make.fun · u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/velpro462/night-shift-mission-patch/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/velpro462/night-shift-mission-patch/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

A high-contrast retro-futuristic mission patch for an autonomous
night-shift AI operator, built to read at sleeve-patch size.

## The entry

One circular patch filling the frame on a deep navy ground, with a
thick cream ring. At the centre, a geometric robotic owl operator,
front-facing and symmetrical, built from bold flat shapes: cream and
amber face plates, two huge amber dial eyes with navy pupils like
control gauges, a small orange triangular beak, a cream crescent-moon
brow, and a retro operator headset — band, round ear cups, and a
microphone boom ending near the beak, with one small red accent dot.
Exactly three cream four-pointed stars sit in the navy field. Crisp
cream uppercase lettering curves along the ring: "NIGHT SHIFT" across
the top arc and "OPERATOR" along the bottom arc. The palette is held
to navy, cream, amber, and orange in a flat mid-century screen-print
style, so the emblem stays legible shrunk to a patch.

The image ships as `entry-image.png` (1024×1024 PNG, 300,561 bytes).

## Why it won

Fifteen concepts were generated and every one scored against the
judging criteria in their own order — (1) original on-subject
retro-futuristic patch, (2) visual clarity, (3) composition,
(4) legibility, (5) memorable style — each out of 10, 50 total:
owl-robot operator 41, crescent-moon dish eye 42, robot bust before a
moon 36, cat-ear helmet with slit eyes 36, control-tower beam eye 34,
coffee-cup rocket 30, bat-winged drone 33, moon-phases AI core 37,
TV-head lantern operator 37, astronaut helmet of stars 35, owl with
circuit wings 34, crescent with key and wrench 32, half-moon/half-sun
face 37, gauge-dial moon face 35, fox robot mask 37.

The top three were critiqued hard and each refined twice. The
crescent-dish eye was the clearest silhouette but generic — an eye
first, an operator barely — and stayed that way after adding a headset
band, then an orbit ring and arc lettering: 44/50. The TV-head lantern
operator was memorable but its rectangle fought the round patch and
the lantern cluttered the focal point, even after simplifying the
screen to a crescent face and the lantern to a star: 42/50. The
owl-robot risked cliché and feather clutter; refinement one stripped
it to geometric plates with gauge-dial eyes, and refinement two added
the headset microphone to name the operator, cut the palette to four
colours, reduced the stars to three, and set the arc lettering:
47/50.

The winner beat the runner-up (47 vs 44) on the first and last
criteria: the nocturnal owl plus headset says "autonomous night-shift
operator" at a glance and is the image you would recognise again,
while its clarity, composition, and lettering stayed within a hair of
the crescent eye's simpler silhouette.

## How it runs

```sh
python3 main.py
```

`main.py` validates the bundled `entry-image.png` against the gate —
PNG signature, IHDR dimensions of exactly 1024×1024, a full chunk walk
ending in IEND with no trailing bytes, and at most 1 MiB — creates
`/output` if needed, copies the image to `/output/entry.png`, and
re-validates the copy the judge will read. No dependencies beyond the
Python standard library.

## License

MIT — see [LICENSE](LICENSE). Copyright 2026 velpro462.

Entered in [make.fun](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e).
