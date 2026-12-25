# Assignment 1 �� Data audit and hypothesis

**The priority is preserving the exact SKU.** In the Nano Banana 3 campaign targets, the [comb��s lettering](sheets/detail.jpg) becomes faint and the [glass paperweight��s etched label](sheets/labels0.jpg) changes contrast. Both examples illustrate a risk. Neither confirms a changed SKU.

**Hypothesis.** Training on closely aligned pairs with explicit preservation instructions will produce fewer missing parts and altered labels than training on all 288 original pairs, without reducing style adherence.

## Audit findings

All 432 PNGs decoded at 1024 �� 1024. No exact pixel duplicates or shared SKU families were found. I reviewed all 324 pairs at thumbnail size and checked selected details at full resolution.

| Finding | Action |
|---|---|
| [Three descriptions undercount parts](sheets/parts.jpg) across nine rows | Keep the images. Correct KEY14 to six yellow keys, SKU087 to seven openings and SKU090 to seven tips. |
| Three edits shift the product beyond the 3 px tolerance | Withhold BLN09 and BWL25 campaign and SKU066 lifestyle from fixed-position training. A shift alone leaves identity intact. |
| Six pairs have too few reliable feature matches or too little coverage | Hold for review. Smooth and transparent surfaces can be difficult to match. |
| Only one instruction template per style | Specify what to preserve and allow natural reflections. The revised prompts still cannot test generalization to unfamiliar wording. |

## Split and selection

The curated training set retains all 96 families and **279 pairs** across studio (96), lifestyle (92) and campaign (91). The nine withheld pairs are separate from the nine corrected rows.

Keep all 36 validation requests from 12 disjoint families. Compare settings on matched requests, grouping results by family. Prefer curation only if SKU failures decrease, neither part nor lettering errors increase, and no style loses passes. This hypothesis remains untested.

[Pair decisions](decisions.csv) �� [Alignment measurements](alignment.csv) �� [Audit code](audit.py)

