# Assignment 2 · Three approaches to product scene editing

**Status.** The [Colab notebook](MELI_Klein.ipynb) downloaded the weights and checked the validation paths. Its saved output reports CPU-only PyTorch and no CUDA. The run stopped before Base inference. LoRA training, reload and the ablation remain untested.

## Comparison

| Method | How it works | Main risk |
|---|---|---|
| A · Prompt-only FLUX.2 [klein] Base 4B | Supply the catalog photo, style ID and scene instruction. Ask for changes to lighting and surroundings while preserving scale, position, parts and text. | Regeneration can redraw details even when the style is convincing. |
| B · Foreground compositing | Extract the product with GrabCut, feather its edges and place it over a fixed background with a soft shadow. | White areas can remain between parts, and clear materials can lose their edges. |
| C · Shared LoRA | Freeze Base, train one low-rank adapter on paired edits and repeat A with the adapter enabled. | The adapter may learn the scene palette while still changing product geometry or lettering. |

B was run separately on 36 requests. The current submission folder no longer contains those images or the compositing script. The notebook’s Section 3 runs A only. Nano Banana 3 generated the supplied references and targets. A comparison against one target per request cannot establish which model is generally better.

## Why one shared adapter?

The 279 pairs cover only **96 distinct products**. Each style has 91–96 examples and one prompt template. That may be enough to learn recurring colors, lighting and props. Preserving an unfamiliar transparent edge, key count or wordmark requires a different capability. A standard paired loss gives small details little weight relative to the whole image.

I expect style to improve more readily than SKU fidelity. One adapter shares preservation examples across styles, while the style ID and instruction select the scene. Three separate adapters would each see roughly a third of the pairs. This pilot is image-conditioned editing. It has no explicit inpainting mask.

## Pilot recipe

1. Use the [Base checkpoint](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B/tree/a3b4f4849157f664bdbc776fd7453c2783562f4d) and the notebook dependency cell with Diffusers 0.38.0. The recorded Base revision is linked above. The download cell resolves the current revision.
2. On a BF16 CUDA runtime, place the dataset images under `/content/MELI_data/images/` and both Assignment 1 manifests under `/content/MELI_data/`. Run Sections 1A, 2 and 3. Use 1024 × 1024, 50 steps, guidance 4.0 and seed 42 plus the request index sorted by family and style.
3. For C, run the training helpers and enable `TRAIN_LORA`. Use rank and alpha 8, AdamW at 0.0001, batch size 1, two accumulation steps and 144 updates. Condition on the clean catalog and prompt. Predict flow velocity on noisy target tokens.
4. To complete the comparison, reload the saved adapter into a fresh Base pipeline, verify the restored weights and repeat A with identical prompts, inputs and seeds. The notebook still needs this adapted inference step. Record runtime, peak GPU memory, logs and outputs.

**Ablation.** Replace only the revised training instructions with `original_instruction` for the same 279 pairs. Hold sample order, updates and validation prompts fixed. This isolates wording. A separate 288-pair control is needed to test the full audit hypothesis.
