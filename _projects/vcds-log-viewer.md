---
title: Car data log viewer
order: 3
category: Software / Python
summary: A Python tool that graphs the sensor data recorded by VCDS, the diagnostic software I use on my car, so I can spot problems without scrolling through a spreadsheet.
hero: /assets/img/projects/vcds-log-viewer/plot-whole.png
hero_alt: Line graph of short-term fuel trim, bank 1, over a 22-second VCDS log, produced by the tool
card_image: /assets/img/projects/vcds-log-viewer/plot-card.png
facts:
  - label: Role
    value: Final project for COMP 112, Wesleyan
  - label: When
    value: Fall 2026
  - label: Status
    value: Working, with support for more log types planned
  - label: Tools
    value: Python, pandas, matplotlib
  - label: Input
    value: Data logs (CSV files) recorded from my 2006 Audi A3
---

## Goal

VCDS is diagnostic software for Audi and Volkswagen cars. I plug my laptop into the car, and it records live data from the sensors while I drive. Each recording is saved as a long CSV file, and at higher sample rates a few minutes of driving is thousands of rows across many columns. Reviewing them by scrolling through numbers was overwhelming. I wanted a tool that turns a log into a graph I can read at a glance, then lets me zoom into a time range if something looks off.

## How it works

1. **Checks the file.** It only accepts OBD logs, which hold the standard engine data that all modern cars report. The second line of a real log starts with `OBD`, so anything else is rejected with a message.
2. **Loads and cleans it.** It reads the CSV with pandas and strips the extra headings and columns VCDS adds.
3. **Reports the basics.** It prints the log duration, the sample rate and a numbered list of fields.
4. **Graphs a field.** You pick a field by number, then choose the whole log or a section between two times.

Every prompt is checked: a field number that doesn't exist, a mode other than whole or section, or a time outside the log asks again instead of crashing. A wrong path, a non-VCDS file or a file that isn't text gets a clear message and another try.

## Making the file readable

A raw VCDS log can't be loaded into pandas as-is. It starts with a line of date and software info, then the `OBD` line, then two header rows. Every field also has its own time-stamp column, and the rows begin and end with empty columns:

<figure class="figure figure-wide figure-full">
  <a href="{{ '/assets/img/projects/vcds-log-viewer/raw-csv.png' | relative_url }}"><img src="{{ '/assets/img/projects/vcds-log-viewer/raw-csv.png' | relative_url }}" alt="Spreadsheet view of a raw VCDS log: a date and software line, an OBD line, two header rows, then columns of time stamps and fuel-trim values" loading="lazy"></a>
  <figcaption>Raw output of a VCDS data log (fuel_trims.CSV), opened in a spreadsheet.</figcaption>
</figure>

The loader skips the first three lines and reads the file as Latin-1 text. A cleanup step then drops the repeated time stamps and the empty columns, and renames the first time column to `Time(s)`:

```python
def clean_file(df):
    drop = []
    for col in df.columns:
        if col[0:5] == 'STAMP' and col != 'STAMP':
            drop.append(col)
        elif col[0:7] == 'Unnamed':
            drop.append(col)
    df = df.drop(columns=drop)
    df = df.rename(columns={'STAMP': 'Time(s)'})
    return df
```

Removing the extra headers and time columns leaves one time column plus the actual fields, which makes the file much easier to parse with pandas.

## Using it

A run on a fuel trim log from my car. Fuel trim is how much the engine is correcting its fuel mixture, as a percentage:

```text
please input VCDS OBD log or stop to end: fuel_trims.CSV
Log duration: 22 seconds
Sample rate: 2.399  samples/sec
field 1 : Short Term Trim - Bank 1 ( %)
field 2 : Short Term Trim - Bank 2 ( %)
field 3 : Long Term Trim - Bank 1 ( %)
field 4 : Long Term Trim - Bank 2 ( %)
 Enter the channel number to plot:1
Plot whole log(w) or a section(s)?s
log runs from 0.41 to 22.92 seconds
start time(s):10
end time(s):16
```

<div class="gallery gallery-wide gallery-plot">
{% include figure.html src="/assets/img/projects/vcds-log-viewer/plot-whole.png" caption="The whole log: short-term fuel trim, bank 1." alt="Line graph of short-term fuel trim, bank 1, across the full 22-second log" %}
{% include figure.html src="/assets/img/projects/vcds-log-viewer/plot-section.png" caption="The same field, zoomed into 10–16 s." alt="Line graph of short-term fuel trim, bank 1, between 10 and 16 seconds" %}
</div>

## Result

The graphs gave me a quick check that the fuel trims showed no abnormalities, which would have taken far longer by reading the CSV.

Because the tool only accepts OBD logs, it can't open module-specific logs, such as the transmission logs I used to diagnose a clutch chirp.

## Next

Add support for module-specific logs, which use a different file format from OBD logs.

## Full code

The complete program: 163 lines of Python. [View it on GitHub](https://github.com/dlaconte/dlaconte.github.io/blob/main/_includes/code/vcds_log_viewer.py).

<details markdown="1">
<summary>Show the code</summary>

```python
{% include code/vcds_log_viewer.py %}
```

</details>

