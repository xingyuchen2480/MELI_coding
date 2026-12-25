# Assignment 3 �� Style and SKU fidelity

**Evidence available.** An earlier review covered 36 fixed-background composites. The examples below are visual observations. The original grid is absent from this submission, and the GPU run stopped before FLUX generated images. A matched comparison and numerical scores remain unavailable.

| Method | Style score | SKU pass count | Evidence |
|---|---|---|---|
| Prompt-only Base | Unmeasured | Unmeasured | CUDA check failed |
| Foreground composite | Unscored | Unscored | Qualitative review only |
| Shared LoRA | Unmeasured | Unmeasured | No trained adapter |

## What the composite review showed

- **SKU112, chess set.** Individual pieces, board pattern and front badge remained visible. Copying opaque foreground pixels worked well here.
- **FLT33, coffee dripper.** The mask removed substantial portions of the transparent cone. The missing shape fails SKU fidelity even if the scene matches the requested style.
- **SKU109, clothes rack.** White patches remained between the bars. This is a blending defect. Score it separately from a missing or altered bar.

## Matched review protocol

Use all 36 held-out requests. Match catalog images across methods and prompts and seeds across diffusion runs. Show FLT33 in studio, lifestyle and campaign with columns for catalog, supplied target, Base, composite and LoRA. The target illustrates style. Judge identity against the catalog.

| Axis | Rule |
|---|---|
| Style | Score 0 for a miss, 1 for partial and 2 for clear. Look for restrained directional studio light, natural everyday context at plausible scale, or saturated geometry and graphic shadows. |
| SKU fidelity | At full resolution check shape, defining parts, color variant, material and readable lettering. Any changed attribute fails. Flag unreadable source text for review. |
| Acceptance | Require style 2 and an SKU pass. Reject visible cutout defects or duplicate products even when both scores pass. |

Report each axis and joint acceptance per style out of 12. Group paired changes by family because the three edits share one product. No four-step serving comparison was run.

