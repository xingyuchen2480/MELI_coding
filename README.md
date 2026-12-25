# MELI �� Product scene editing

Can a small image model change the scene while preserving the exact product?

| Section | Evidence and decision |
|---|---|
| [1 �� Data audit](assignment.1/) | 279 curated training pairs and 36 held-out requests |
| [2 �� Three approaches](assignment.2/) | Prompt-only FLUX.2 [klein] Base 4B, foreground compositing and a shared LoRA proposal |
| [3 �� Evaluation](assignment.3/) | Qualitative findings and separate criteria for style and product fidelity |
| [4 �� Serving decision](assignment.4/) | Retain Base as the reference and defer deployment |
| [5 �� Further experiments](assignment.5/) | Test masked editing before expanding fine-tuning |

**Run status.** The [Colab notebook](assignment.2/MELI_Klein.ipynb) stopped at the CUDA check. FLUX inference, adapter training and reload remain unverified.

## Reproduction

Place the separately supplied candidate pack in `synthetic-product-scenes-candidate/` at the repository root, with `images/` and `pairs.jsonl` inside. The audit used Python 3.12, Pillow 11.1.0, NumPy 1.26.4 and OpenCV 4.10.0.

~~~sh
cd assignment.1
python audit.py --sheets
python inspect_labels.py
python parts.py
python alignment.py
python decisions.py
~~~

See [Assignment 2](assignment.2/README.md) for GPU requirements and inference settings. The original dataset and model weights are distributed separately.

The two JSONL manifests stay local. The audit generates `train_candidate.jsonl` through `decisions.py`. To create `val_candidates.jsonl` from the supplied split, run this command inside `assignment.1`.

~~~sh
python -c "from audit import rows; import json,pathlib; pathlib.Path('val_candidates.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in rows if r['split']=='validation'),encoding='utf8')"
~~~
