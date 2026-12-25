# Assignment 5 · Further experiments and unseen products

## First experiment · Protect the product during inference

I would test masked background editing before collecting a larger training set. It directly addresses the failure we care about and can be compared with Base without training another adapter.

1. Use the 12 validation families to compare prompt-only Base with a mask-guided variant under matched prompts, seeds and step counts.
2. During denoising, blend the catalog latent at the current noise level into the protected product interior. Let the model edit the background, contact shadow and a narrow boundary region.
3. Protect labels and small parts. Allow light through clear regions and inspect glass separately. A bad mask can erase thin structures, so compare against ordinary compositing as well.

If the mask improves identity but leaves visible seams, test a dedicated inpainting model with the same masks. If failures persist across unseen shapes and materials, expand the paired dataset and test supervised fine-tuning (SFT). Prioritize new SKU families, verified text, thin structures, reflective surfaces and varied backgrounds. Compare a shared LoRA with broader fine-tuning on the same expanded split to isolate the effect of model capacity.

## Frozen test · 18 new families, 54 requests

Freeze prompts, masks, checkpoints and seeds before the panel test. Run Base, compositing and the reloaded LoRA if available. Include the selected masked variant only if configured before seeing the test set. Use the same catalog and style per request and match diffusion seeds.

Two reviewers independently score randomized outputs using the [style and fidelity rubric](../assignment.3/README.md). Record disagreements before adjudication. For glass, reflective surfaces and fine structures, inspect contours and reflections at full resolution. Transcribe readable labels against the catalog. Report subgroup counts and flag missing coverage.

## What would change the decision?

I would advance a candidate to a supervised pilot only if it meets all of these proposed thresholds.

- **Identity** requires zero confirmed SKU changes in 54 requests, including zero corrupted readable labels.
- **Quality** requires at least 49 of 54 accepted, with at least 16 of 18 in each style.
- **Improvement** requires at least three more accepted images than Base, with no style regression, or equal acceptance in every style at least 15% cheaper per accepted image.
- **Operations** must meet the [latency and cost limits](../assignment.4/README.md).

Otherwise keep Base as the reference and investigate paired failures. Report wins and losses by family. Even a clean result across 18 families is insufficient to certify rare-error performance for automated publishing.

