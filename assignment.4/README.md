# Assignment 4 · Serving decision

**Keep prompt-only FLUX.2 [klein] Base 4B as the reference. Defer deployment of the LoRA.** The GPU run stopped before inference, so neither method has demonstrated production readiness. There is no measured gain to justify maintaining an adapter yet.

The main concern is a plausible scene that misrepresents the item. A missing glass wall or altered wordmark can make an attractive image unusable. The composite review also showed why copying the foreground is unreliable for transparent products.

## Proposed release criteria

| Check | Decision rule |
|---|---|
| Quality | Require a clear style match, unchanged SKU and clean edges for each accepted image. Use the [unseen-family test](../assignment.5/README.md) before promoting any method. |
| Latency | Record median and p95 end-to-end time, including masking, checks and retries. Report cold starts separately. Allow at most 10% higher p95 than Base for a quality improvement. |
| Cost | Divide total GPU, processing, review and retry costs by accepted images. Require cost per accepted image at or below Base. If none pass, report zero accepted and no cost estimate per acceptance. |

These are proposed thresholds. There are no measured FLUX latency or cost figures. The earlier composite runtime covered local image processing only and cannot establish the cost of a generative service.

## Fallback

If an adapted edit fails review, try Base once and apply the same checks. If the product is still ambiguous, retain the original catalog photo and flag the request for review. Never publish an uncertain SKU automatically.
