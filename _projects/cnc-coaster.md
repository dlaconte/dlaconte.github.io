---
title: Two-sided aluminum coaster production
order: 1
category: CNC / CAM
summary: Overhauled an early-stage CAM program into a repeatable, two-sided production workflow the department still runs.
hero: /assets/img/projects/cnc-coaster/hero.jpg
hero_alt: Finished two-sided aluminum coaster held in hand
card_image: /assets/img/projects/cnc-coaster/batch-six.jpg
result: 5.5 → 2.75 hrs
result_note: Total time per part, including setup, prep and machining. Cycle time alone went from 42 to 37 min.
facts:
  - label: Role
    value: CNC/CAM Technician, Wesleyan College of Design and Engineering Studies
  - label: Tools
    value: Fusion CAM, Tormach PCNC 1100
  - label: When
    value: April 2026 – present
  - label: Status
    value: In departmental use
---

## Goal

Cut the total time per part, improve surface finish, and make two-sided production repeatable.

## Baseline

I used a part from the original program as a baseline. The pocket floors had a poor finish, and a lip on the edge of the chamfer kept it from being smooth.

<div class="gallery gallery-tall gallery-3">
{% include figure.html src="/assets/img/projects/cnc-coaster/baseline-chamfer-lip.jpg" caption="Baseline: a lip on the edge of the chamfer." alt="Close-up of the original coaster's chamfered edge, showing a lip" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/baseline-floor.jpg" caption="Baseline: poor floor finish in the pockets." alt="Original coaster's logo face with visible tool marks on the pocket floors" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/baseline-back.jpg" caption="Baseline: back face." alt="Back face of the original coaster with engraved logo" %}
</div>

## What I did

- Rebuilt the CAM toolpaths for both faces and removed redundant tool changes.
- Designed end reference notches that give the second operation a reliable, repeatable locating feature.
- Reworked workholding around those notches, which eliminated a bandsaw operation between milling steps, along with several other non-CNC processing steps.

## CAM

### Reducing operation times

I went through the program looking for operations that could run faster and tool changes that could be removed, which brought the full cycle from 42 to 37 minutes. The top-face chamfer and engraving are one example: the same features went from 9:20 to 6:06, about 35% less machining time.

<div class="gallery gallery-cad gallery-wide">
{% include figure.html src="/assets/img/projects/cnc-coaster/cam-time-old.png" caption="Example, before: chamfer and engraving operations in the original program, 9:20." alt="Fusion CAM showing the original program's three chamfer and engraving operations with a total machining time of 9 minutes 20 seconds" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/cam-time-new.png" caption="Example, after: the same operations in my rebuilt program, 6:06." alt="Fusion CAM showing the rebuilt program's chamfer and engraving operations with a total machining time of 6 minutes 6 seconds" %}
</div>

### Floor finish

The original program left uneven, overlapping cutter marks on the pocket floors. I replaced it with a roughing pass followed by custom finishing passes, which leave an even, consistent pattern.

<div class="gallery gallery-wide">
{% include figure.html src="/assets/img/projects/cnc-coaster/floor-before.jpg" caption="Before: center pocket floor from the original program." alt="Close-up of the original coaster's center pocket, with uneven, overlapping cutter marks on the floor" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/floor-after.jpg" caption="After: the same pocket from my program." alt="Close-up of the same pocket on the new coaster, with an even, concentric finishing pattern on the floor" %}
</div>

The toolpaths behind the new finish:

<div class="gallery gallery-cad gallery-3">
{% include figure.html src="/assets/img/projects/cnc-coaster/cam-roughing.png" caption="Roughing pass on the pocket floor." alt="2D pocket roughing toolpath on the coaster's logo face" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/cam-floor-scallop.png" caption="Custom floor finish: scallop pass." alt="Scallop finishing toolpath on a pocket floor" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/cam-floor-inner.png" caption="Custom floor finish: inner pocket contour." alt="Contour finishing toolpath around the inner pocket" %}
</div>

### Toolpaths

<div class="gallery gallery-cad gallery-2">
{% include figure.html src="/assets/img/projects/cnc-coaster/cam-side-1.png" caption="Side 1 CAM: rebuilt toolpaths for the logo face, with fewer tool changes." alt="Fusion CAM toolpaths for side 1, the logo face of the hexagonal coaster" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/cam-side-2.png" caption="Side 2 CAM: corner pockets and back-face engraving." alt="Fusion CAM toolpaths for side 2" %}
</div>

## Machining

I start by cutting the stock into 5 × 5 inch squares on the bandsaw. Next I mill notches into the ends of each blank, which gives me a repeatable way to locate the part when I flip it for the second side.

<div class="gallery gallery-tall gallery-3">
{% include figure.html src="/assets/img/projects/cnc-coaster/stock-cut.jpg" caption="Cutting the stock into 5 × 5 inch squares." alt="Aluminum plate being cut into square blanks on a bandsaw" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/end-notches.jpg" caption="Prepping the stock: milling the end notches." alt="End mill with coolant machining notches into the end of the aluminum stock" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/side-1-in-vise.jpg" caption="Side 1 machined into the plate stock, held in the vise." alt="Side 1 machined into aluminum plate stock, held in the mill vise" %}
</div>

### Flycut clearance

I face the stock with a 3 inch diameter flycutter, which passes less than half an inch from the mill's rotary axis. I had to set up the toolpath so it would never hit the rotary axis while still leaving the flycut finish I wanted.

<div class="gallery gallery-tall gallery-2">
{% include figure.html src="/assets/img/projects/cnc-coaster/flycut-clearance-1.jpg" caption="The 3 inch flycutter at the edge of the part, with the rotary axis on the left." alt="Flycutter on the mill spindle positioned just past the rotary axis" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/flycut-clearance-2.jpg" caption="Less than half an inch between the flycutter and the rotary axis." alt="Second view of the flycutter clearing the rotary axis" %}
</div>

## Result

Time per part was cut in half, from 5.5 to 2.75 hours, with better surface finish across all features. The department still uses the workflow.

<div class="gallery">
{% include figure.html src="/assets/img/projects/cnc-coaster/first-front.jpg" caption="My first coaster from the new program, logo face." alt="First coaster from the new program, logo face, held in hand" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/first-back.jpg" caption="First coaster, back face." alt="First coaster from the new program, back face with engraved logo" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/batch-six.jpg" caption="A small production batch." alt="Six finished coasters laid out on a table" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/batch-front.jpg" caption="Batch parts, logo face." alt="Several finished coasters showing the logo face" %}
</div>

## Soft jaws

I designed and milled a set of soft jaws to cut out the setup work I repeat on every part:

- **No more probing each part.** I currently probe 4 times per part. With the soft jaws, I should only have to set the coordinates once at the start.
- **Fewer tool changes.** I can flip the part in the jaws and keep using the same tool. For example, I can engrave one side, flip the part, and engrave the other side without a tool change.
- **No end notches.** The jaws locate the part, so I can drop that prep step.

<div class="gallery gallery-cad gallery-2">
{% include figure.html src="/assets/img/projects/cnc-coaster/soft-jaws.png" caption="Soft jaw design." alt="CAD model of a soft jaw with a locating ledge and two mounting holes" %}
</div>

<div class="gallery gallery-tall gallery-3">
{% include figure.html src="/assets/img/projects/cnc-coaster/soft-jaws-milling-1.jpg" caption="Milling the jaw profile." alt="Aluminum soft jaw blank in the vise being milled with coolant" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/soft-jaws-milling-2.jpg" caption="Finishing pass along the jaw." alt="End mill cutting along the length of the soft jaw with coolant spraying" %}
{% include figure.html src="/assets/img/projects/cnc-coaster/soft-jaws-finished.jpg" caption="The finished pair on the vise." alt="Pair of finished machined aluminum soft jaws mounted on the mill vise" %}
</div>
