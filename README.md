# VolumeCalc

Free Volume Calculator for common shapes, with results in ft³, m³, liters and gallons.

It handles ten shapes in metric or imperial units and shows the working for each result. You can add shapes together, count bags and convert units.

## Use it

**[Open the Volume Calculator](https://aliyankhaliq32-web.github.io/Volume-Calculator-/)**

To use it offline, download this repository and open `index.html` in your browser. There's nothing to install.

- `index.html`: the calculator page
- `calculator.js` and `style.css`: the calculator logic and the site design
- `images/`: pictures made for this site
- `fonts/`: Figtree and Source Serif 4, under the SIL Open Font License
- `volume-calculator-guide.html`: the guide as a web page

## Guide

[Understanding Volume: How a Volume Calculator Can Help](volume-calculator-article.md) covers:

- Formulas and worked examples for cubes, boxes, cylinders, spheres, cones and pyramids
- How to measure, including irregular shapes
- Converting between cubic feet, cubic yards, cubic meters, liters and gallons
- Common mistakes to avoid

## Edit the site

The pages are built by the scripts in `_src`. Change the text or layout there, then run `python3 _src/build.py` from the project folder.
