# Figure 1a — Ancestral vertebrate phylogeny

This schematic places selected vertebrate lineages on a geological timescale.
Triangle widths are proportional to the number of extant genomes in each
group. The double break omits the interval from 150 Ma to the present. The short
branches to Cephalochordata and Cyclostomata are schematic and do not
indicate extinction dates.

## Source data

The VGP Phase 1 dataset freeze contains 581 genomes. The six groups represented by triangles
here represent 564 genomes after excluding invertebrate outgroups and
removing duplicate entries for some vertebrate species.

The *Available reconstructions* spreadsheet (accessed 14 December 2026)
provided the ROADIES node ages, rounded to the nearest million years, and
genome counts for five groups. The coelacanth is represented by one genome
at the Sarcopterygii split.

[draw.py](draw.py) contains the tree topology, geological intervals, node
ages and genome counts. No external data files are required.

The supplementary data citation is pending. See the [publication checklist](../../../TODO.md#figure-1a).

## Reproduction

Run these commands from this directory. The script was tested with Python
3.11.17 and Matplotlib 3.11.2.

```sh
python -m pip install matplotlib==3.11.2
python draw.py
```

The script uses Arial when available and falls back to DejaVu Sans.

## Outputs

The script writes two files to `outputs/` and replaces them on subsequent runs.

- `Vertebrate_ancestral_timeline.pdf` — vector figure for publication.
- `Vertebrate_ancestral_timeline.png` — 3510 × 2196 pixels at 180 dpi.
