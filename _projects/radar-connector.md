---
title: Injection-molded wireless power connector
order: 2
category: Injection molding
summary: Designed and injection molded a polypropylene bracket that gives my radar detector a magnetic power connection to its mount, iterating on 3D-printed mold inserts.
hero: /assets/img/projects/radar-connector/final-pair.jpg
hero_alt: The two finished molded brackets, wired with braided cable, with the magnetic pogo-pin connectors facing up
card_image: /assets/img/projects/radar-connector/final-pair.jpg
result: 0.038 mm
result_note: Standard deviation of the connector slot across 25 molded mount brackets, about 0.0015 in. 75 parts molded in total.
facts:
  - label: Role
    value: Solo project for a class (design, molds, molding)
  - label: Process
    value: 120 psi benchtop injection molder
  - label: Material
    value: Polypropylene
  - label: Mold inserts
    value: PETG (FDM) for early iterations, then SLA resin on a Form 4. Final inserts in Formlabs Grey V5
  - label: Status
    value: Complete
---

## Goal

Give my radar detector a magnetic power connection to its mount. Molded brackets hold a magnetic pogo-pin connector between the detector and the mount, so power connects when the detector is set in place. A molded cap fits over the ends of the parts for cable management.

## Fitting an existing system

The hardest part was that I had to work within the bounds of a pre-existing system. I couldn't change the detector, the mount or the pogo-pin connector, so my parts had to fit all three. Since I was relying on multiple press fits in my design, I had to make sure those worked along with the features that interact with the detector and the mount.

I worked in this order:

1. Measured the detector and mount and modeled them as rough bodies.
2. Drew the bracket profiles around them, so the mounting points were part of the design from the start.
3. Modeled the pogo-pin connector. It is press-fit into the brackets, which made it the most critical tolerance.
4. 3D printed the brackets and checked them on the real detector and mount before molding.

<div class="gallery gallery-3">
{% include figure.html src="/assets/img/projects/radar-connector/cad-detector-mount.jpg" caption="Rough model of the detector and mount, with the brackets built around them." alt="CAD model of the radar detector body with bracket shapes at its mounting end" %}
{% include figure.html src="/assets/img/projects/radar-connector/cad-bracket-profile.jpg" caption="Bracket profile drawn to fit the existing geometry." alt="CAD sketch of the bracket profile over the bracket body" %}
{% include figure.html src="/assets/img/projects/radar-connector/fit-check-print.jpg" caption="Fit check with 3D-printed bracket prototypes before molding." alt="Yellow 3D-printed bracket prototypes fitted to the radar detector and mount" %}
</div>

## Design

I modeled the brackets, the cap and the connector in Fusion. The connector is 14.50 × 4.00 mm overall with a 12.50 mm body, and everything else is sized around it.

<div class="gallery gallery-cad gallery-3">
{% include figure.html src="/assets/img/projects/radar-connector/cad-l-bracket.png" caption="Final L-bracket, with the mounting tab, screw hole and connector slot." alt="CAD model of the L-shaped bracket with a square mounting tab and an oval connector slot" %}
{% include figure.html src="/assets/img/projects/radar-connector/cad-l-bracket-side.png" caption="L-bracket, side view." alt="Side view of the L-bracket CAD model" %}
{% include figure.html src="/assets/img/projects/radar-connector/cad-bracket.png" caption="Short bracket version, with the connector slot." alt="CAD model of the bracket with an oval connector slot and a mounting hole in one tab" %}
{% include figure.html src="/assets/img/projects/radar-connector/cad-clip.png" caption="Cable-management cap that fits over the ends of the parts." alt="CAD model of the small cable-management cap with a raised oval collar" %}
{% include figure.html src="/assets/img/projects/radar-connector/cad-connector.png" caption="Model of the magnetic pogo-pin connector, used to size its pocket." alt="CAD model of the pogo-pin connector with two magnet faces and two pin holes" %}
{% include figure.html src="/assets/img/projects/radar-connector/cad-connector-sketch.png" caption="Connector dimensions: 12.50 mm body, 14.50 mm overall, Ø3.00 magnets and Ø1.50 pins." alt="Dimensioned sketch of the pogo-pin connector" %}
</div>

## Mold setup

An aluminum mold frame holds a pair of interchangeable insert halves, so each new design only needs new inserts. The inserts were sized to the frame's pockets, and the frame's pins keep the halves aligned. Parts were shot in polypropylene on a 120 psi benchtop molder.

<div class="gallery gallery-tall">
{% include figure.html src="/assets/img/projects/radar-connector/benchtop-molder.jpg" caption="120 psi benchtop injection molder with the mold clamped in its vise." alt="Benchtop injection molder with a heated barrel over an aluminum mold held in a vise" %}
{% include figure.html src="/assets/img/projects/radar-connector/mold-open.jpg" caption="Mold open, showing both insert halves, the gate and the runner." alt="Two aluminum mold frame halves holding black printed inserts, with gate and runner visible" %}
{% include figure.html src="/assets/img/projects/radar-connector/mold-pocket-calipers.jpg" caption="Measuring the frame pocket (50.85 mm) to size the inserts." alt="Digital calipers measuring the pocket of the aluminum mold frame at 50.85 mm" %}
{% include figure.html src="/assets/img/projects/radar-connector/polypropylene.jpg" caption="Polypropylene pellets: 420–430 °F setpoint, 80–120 °F mold temperature." alt="Jar of violet polypropylene pellets labeled with temperature setpoints" %}
</div>

<div class="gallery gallery-cad">
{% include figure.html src="/assets/img/projects/radar-connector/cad-mold-cavity.png" caption="Bracket mold, cavity half with the sprue." alt="CAD model of a mold insert half with the bracket cavity and a tapered sprue" %}
{% include figure.html src="/assets/img/projects/radar-connector/cad-mold-core.png" caption="Bracket mold, core half with the boss that forms the connector pocket." alt="CAD model of the opposite mold insert half with a raised oval boss" %}
{% include figure.html src="/assets/img/projects/radar-connector/cad-clip-mold-cavity.png" caption="Cap mold, cavity half with the gate and sprue." alt="CAD model of the cap mold insert half with a small cavity and tapered sprue" %}
{% include figure.html src="/assets/img/projects/radar-connector/cad-clip-mold-core.png" caption="Cap mold, core half with the pin that forms the collar's opening." alt="CAD model of the cap mold insert half with a core pin" %}
</div>

## Iterating with FDM inserts

Early inserts were FDM printed in PETG, which made each change to the part cheap and fast to test. Early shots had flash and incomplete fills, and the bracket grew from a short version to the full L-bracket with a mounting tab.

Every CAD change was checked against the process. Thin fins short-shot at 120 psi, so I thickened the radar-side bracket's fins from 0.65 to 1.5 mm. Holes went where a screw core could form them, and the cover kept even walls of about 1 mm so it filled evenly.

<div class="gallery gallery-tall">
{% include figure.html src="/assets/img/projects/radar-connector/early-shot-flash.jpg" caption="An early shot on a PETG insert, with heavy flash." alt="Orange polypropylene shot over a purple printed insert, with large flash around the part" %}
{% include figure.html src="/assets/img/projects/radar-connector/fdm-insert-shot.jpg" caption="A cleaner shot on an FDM insert, sprue and runner still attached." alt="Orange FDM insert in the mold frame with a black sprue and runner" %}
{% include figure.html src="/assets/img/projects/radar-connector/shot-on-insert.jpg" caption="L-bracket shot on a PETG insert." alt="Black molded L-bracket with sprue still attached, sitting on a blue printed insert" %}
{% include figure.html src="/assets/img/projects/radar-connector/parting-line-flash.jpg" caption="Flash squeezed out at the parting line." alt="Black bracket between its mold halves with white plastic squeezed out at the parting line" %}
{% include figure.html src="/assets/img/projects/radar-connector/white-clip.jpg" caption="Molded cable-management cap." alt="Small white molded cap with a round collar" %}
{% include figure.html src="/assets/img/projects/radar-connector/all-iterations.jpg" caption="Every molded part: caps, short brackets and full L-brackets." alt="All molded parts laid out: small caps, short brackets and full L-shaped brackets" %}
</div>

## Moving to resin inserts

Once the geometry was roughly settled, I switched to SLA resin inserts printed on a Form 4, and made the final set in Formlabs Grey V5. The resin inserts have smoother surfaces and finer detail than the FDM versions, which shows directly on the molded part.

<div class="gallery gallery-tall">
{% include figure.html src="/assets/img/projects/radar-connector/resin-cure.jpg" caption="Resin inserts in the cure station." alt="Two resin mold inserts curing in a Formlabs cure station" %}
{% include figure.html src="/assets/img/projects/radar-connector/resin-vs-fdm-clip.jpg" caption="Cap inserts: FDM (orange) vs. resin (gray)." alt="Orange FDM insert pair above a gray resin insert pair for the cap" %}
{% include figure.html src="/assets/img/projects/radar-connector/all-mold-inserts.jpg" caption="Every insert pair: PETG at top, resin at bottom." alt="Mold insert pairs laid out, PETG prints in purple, pink and tan above clear, amber and gray resin" %}
</div>

{% include figure.html src="/assets/img/projects/radar-connector/resin-vs-fdm-bracket.jpg" caption="Bracket inserts: resin (gray) vs. FDM (blue). The resin halves hold sharper edges and a smooth finish." alt="Gray resin bracket insert pair beside a blue FDM pair of the same design" %}

## Final part

The finished system: a bracket on the detector and one on the mount, each holding half of the magnetic pogo-pin connector, with a molded cover on the cable end.

<div class="gallery gallery-tall">
{% include figure.html src="/assets/img/projects/radar-connector/final-detector.jpg" caption="Detector-side bracket, with the pogo pins exposed." alt="Radar detector with the molded bracket and pogo-pin connector installed on its end" %}
{% include figure.html src="/assets/img/projects/radar-connector/final-on-mount.jpg" caption="Detector seated on its mount." alt="Radar detector on its suction mount with the connector brackets joined and the cable routed away" %}
{% include figure.html src="/assets/img/projects/radar-connector/final-mount-cable.jpg" caption="Mount-side bracket with the cable and cover." alt="Mount-side L-bracket wired with braided cable and the molded cover" %}
{% include figure.html src="/assets/img/projects/radar-connector/final-installed.jpg" caption="Both halves installed." alt="Detector-side and mount-side brackets installed, shown separated" %}
</div>

## Production run

75 parts in total: 25 each of the mount bracket, radar bracket and cover, plus about 15 extra from a non-final mold.

<div class="gallery">
{% include figure.html src="/assets/img/projects/radar-connector/production-batch.jpg" caption="Part of the production run." alt="Many molded black brackets laid out on a workbench" %}
{% include figure.html src="/assets/img/projects/radar-connector/production-run.jpg" caption="The full run laid out by part type." alt="The full production run of brackets and covers laid out in rows by part type" %}
</div>

## Tolerances

The press fit only works if the slot for the pogo-pin connector comes out the same size every time, so I measured that feature on 25 parts of each type.

| Part | Connector size (mm) | Measured mean (mm) | Std. dev. (mm) | Std. dev. (in) |
| --- | --- | --- | --- | --- |
| Mount bracket | 12.50 | 12.317 | 0.038 | 0.0015 |
| Radar bracket | 12.50 | 12.295 | 0.052 | 0.0020 |
| Cover | 14.50 | 14.689 | 0.077 | 0.0030 |

Both bracket slots came out about 0.2 mm smaller than the connector body, which gives the press fit, and their averages are only 0.02 mm apart. The cover came out about 0.2 mm larger than the connector, so it can fit over it.

The brackets were the most consistent because they shrink around a fixed core that forms the slot. The cover varied about twice as much as the mount bracket (p ≈ 0.001), which matches how hard it was to get it to fit. My takeaway was that constrained features hold tolerance.
