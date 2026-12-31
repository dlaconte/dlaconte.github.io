---
title: Audi A3 engine and driveline work
order: 4
category: Automotive
summary: Self-taught diagnosis, repair and maintenance on my 2006 Audi A3 3.2 quattro.
hero: /assets/img/projects/audi-a3/hero.jpg
hero_alt: The Audi A3 on jack stands in a home garage, hood up and front bumper removed
facts:
  - label: Role
    value: Personal project, self-taught
  - label: When
    value: 2025 – present
  - label: Status
    value: Ongoing
  - label: Tools
    value: VCDS (Audi and VW diagnostic software), factory torque specs
  - label: Learned from
    value: Audi service manuals, forums and YouTube
  - label: Car
    value: 2006 Audi A3 3.2 quattro (VR6)
  - label: Shown
    value: DSG clutch diagnosis, propshaft, valve cover gasket and PCV, CV axle, fluids and suspension
  - label: Also done
    value: Engine, transmission and dogbone mounts
---

## Goal

Understand how each system on the car works well enough to diagnose problems and fix them myself, while preparing the car for a future supercharger build.

## DSG clutch diagnosis (in progress)

**Symptom:** A short chirp and shudder, mostly in 2nd gear, when torque builds quickly around 1,900–2,300 rpm.

**Diagnosis:** I used VCDS, a diagnostic program for Audi and VW cars, to record the transmission's sensors while holding 2nd gear up a hill. I added a marker to the recording each time I felt a chirp. The car's DSG transmission has two clutches, and every slip I caught was on K2, the one that drives the even gears. It slips for about 0.1 seconds, then grabs again.

I used the logs to rule out two other causes:

- **The driveline.** The slip is between the engine and the K2 shaft, so it is happening inside the transmission.
- **Clutch pressure.** I recorded K2's pressure on the last run, and it followed what the transmission computer asked for through every slip.

K2 is slipping even with the right pressure on it, which points to the clutch plates or how they grip with the fluid.

<figure class="figure figure-wide">
  <a href="{{ '/assets/img/projects/audi-a3/dsg-slip-chart.png' | relative_url }}"><img src="{{ '/assets/img/projects/audi-a3/dsg-slip-chart.png' | relative_url }}" alt="Two graphs over 1.5 seconds: K2 shaft speed drops to 2080 rpm then jumps to 2304 rpm, while K2 pressure climbs smoothly to 6.41 bar" loading="lazy"></a>
  <figcaption>One slip from my VCDS log. The K2 shaft drops 128 rpm and then jumps 224 rpm (top) while its pressure keeps climbing (bottom). The dashed line is where I marked the chirp.</figcaption>
</figure>

**Next:** Replace the clutch packs, then repeat the same logs to confirm the slip is gone.

## Job 1: Propshaft replacement

**Symptom:** Shudder and vibration under acceleration.

**Diagnosis:** I ruled out the mounts and the axle first. The propshaft had a worn center carrier bearing, and its flex disc showed dry rot and cracking.

**Repair:** I removed the full exhaust, the O2 sensors and the dogbone mount, then installed a new propshaft. I replaced all of the torque-to-yield bolts and torqued them to spec.

<div class="gallery gallery-3">
{% include figure.html src="/assets/img/projects/audi-a3/flex-disc-cracked.jpg" caption="Flex disc with dry rot and cracking" alt="Propshaft flex disc showing dry rot and cracks" %}
{% include figure.html src="/assets/img/projects/audi-a3/propshaft-diagram.jpg" caption="Parts research" alt="Exploded parts diagram of the two-piece propshaft with the part number handwritten beside it" %}
{% include figure.html src="/assets/img/projects/audi-a3/exhaust-removed.jpg" caption="Exhaust off" alt="Complete exhaust system removed and laid out on the garage floor" %}
{% include figure.html src="/assets/img/projects/audi-a3/dogbone-mount.jpg" caption="Pressing out the dogbone mount" alt="Press tool on the dogbone mount under the car" %}
{% include figure.html src="/assets/img/projects/audi-a3/dogbone-bushings.jpg" caption="Old dogbone mount bushings, removed from the subframe" alt="Old dogbone mount bushing held in a gloved hand" %}
{% include figure.html src="/assets/img/projects/audi-a3/old-propshaft.jpg" caption="Old shaft out" alt="Old propshaft section removed and laid on the garage floor" %}
</div>

**Problem:** I started rebuilding the original shaft, but the CV joint between the two sections is discontinued, so I switched to a complete replacement.

<div class="gallery">
{% include figure.html src="/assets/img/projects/audi-a3/cv-joint-disassembled.jpg" caption="CV joint taken apart for the rebuild attempt" alt="Disassembled propshaft CV joint with its balls and cage on a workbench" %}
{% include figure.html src="/assets/img/projects/audi-a3/worn-cv-race.jpg" caption="Worn CV outer race" alt="Worn outer race of the propshaft CV joint" %}
{% include figure.html src="/assets/img/projects/audi-a3/new-propshaft.jpg" caption="New shaft" alt="New propshaft with center bearing, unboxed" %}
{% include figure.html src="/assets/img/projects/audi-a3/exhaust-reinstall.jpg" caption="Reinstalling the exhaust after the new shaft went in" alt="Exhaust being reinstalled under the car after the propshaft replacement" %}
</div>

**Result:** Shudder and vibration eliminated.

## Job 2: Valve cover gasket and PCV

**Symptom:** An oil leak and a whistle from the engine.

**Diagnosis:** The oil was coming from a cracked valve cover gasket, and the whistle was the PCV system.

**Repair:** I put the car in service position, removed the intake manifold, and replaced the valve cover gasket, PCV system and intake manifold gasket. I did the engine and transmission mounts at the same time.

**Problem:** The intake manifold on this engine takes a long time to remove. The service manual calls for shifting the radiators and crash bar forward 3 inches for clearance.

**Result:** Oil leak fixed, PCV system running smoothly, and a 5–7 mpg gain (measured tank to tank).

<div class="gallery gallery-tall gallery-3">
{% include figure.html src="/assets/img/projects/audi-a3/coils-labeled.jpg" caption="Ignition coils removed and labeled by cylinder" alt="Six ignition coils laid out with blue tape labels numbered 1 to 6" %}
{% include figure.html src="/assets/img/projects/audi-a3/valve-cover-off.jpg" caption="Valve cover removed, both cams visible" alt="VR6 cylinder head with the valve cover removed, showing both camshafts and the timing chain" %}
{% include figure.html src="/assets/img/projects/audi-a3/valve-cover-gasket.jpg" caption="Valve cover with the cracked gasket beside it" alt="Underside of the removed valve cover, with the old gasket and seals beside it" %}
</div>

## Job 3: Front CV axle

**Diagnosis:** The front driver-side CV boot was leaking.

**Repair:** I replaced the front driver-side axle.

{% include figure.html src="/assets/img/projects/audi-a3/cv-boot-leak.jpg" caption="Leaking CV boot on the front driver-side axle" alt="CV boot with grease leaking out, under the car" %}

## Job 4: Fluids and suspension

**Maintenance:** I changed the transmission fluid and Haldex fluid, and replaced several suspension components.

<div class="gallery gallery-2">
{% include figure.html src="/assets/img/projects/audi-a3/parts-order.jpg" caption="Parts order: transmission and Haldex fluid, suspension components" alt="Bottles of transmission and Haldex fluid with suspension parts on the garage floor" %}
{% include figure.html src="/assets/img/projects/audi-a3/trans-fluid-fill.jpg" caption="Filling the transmission fluid" alt="Transmission fluid being filled from a bottle through a hose under the car" %}
</div>

## Future: supercharger build

I modeled the supercharger's drive pulley in Fusion from the pulley ring drawing in the [Rotrex Technical Handbook](https://www.rotrexshop.com/wp-content/uploads/2024/03/Rotrex-Technical-Handbook-V1.6.pdf) (see also Rotrex's [technical data](https://www.rotrexshop.com/rotrex-technical-data/)).

<figure class="figure figure-wide">
  <a href="{{ '/assets/img/cad-cam/pulley-drawing.png' | relative_url }}"><img src="{{ '/assets/img/cad-cam/pulley-drawing.png' | relative_url }}" alt="Manufacturer's engineering drawing of the supercharger pulley ring, with a front view, section view, groove profile detail and counterbore detail" loading="lazy"></a>
  <figcaption>The source drawing. Drawing © Rotrex A/S, from the <a href="https://www.rotrexshop.com/wp-content/uploads/2024/03/Rotrex-Technical-Handbook-V1.6.pdf">Rotrex Technical Handbook</a>. Click to enlarge.</figcaption>
</figure>

<div class="gallery gallery-cad gallery-2">
{% include figure.html src="/assets/img/cad-cam/pulley-model.png" caption="Supercharger pulley wheel, modeled from the published drawing." alt="CAD model of a multi-groove supercharger pulley with a counterbored six-hole bolt pattern" %}
{% include figure.html src="/assets/img/cad-cam/pulley-groove-sketch.png" caption="Belt groove profile sketch, revolved into the grooves." alt="Fusion sketch of the pulley's belt groove profile over the modeled grooves" %}
</div>

