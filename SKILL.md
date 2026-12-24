---
name: ml-experiment-tracking-directory
description: Machine-readable Python registry and CLI (mlx-dir) cataloging ML experiment trackers, deterministic replay/trace scorers, model registries/serving, workflow orchestrators, and data/model versioning tools with 70% Default Usable Confidence analog calibration.
---

# ml-experiment-tracking-directory

Use this skill when comparing, filtering, or exporting ML experiment tracking and MLOps tools (`mlx-dir` / `python3 main.py`) across `tracking`, `registry_serving`, `pipeline_orchestration`, and `data_version` categories.

## Quickstart (CLI & Python API)

```bash
python3 main.py list --open-source --self-host
python3 main.py search replay
python3 main.py export --format json
python3 main.py generate
```

```python
from data import TOOLS, Category

self_hosted_trackers = [t.name for t in TOOLS if t.self_host and t.category is Category.tracking]
print(self_hosted_trackers)
```

## Continuous 0-100% Analog Confidence Calibration (70% Default Usable Confidence)

- Record held-out experiment scores, deterministic replay consistency (`replay-diff-kit`), and trajectory efficiency (`agent-trace-scorer`) on a continuous `0-100%` (`0-100`) Analog Confidence scale centered on **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`).
- Runs scoring below `70%` remain retained in the analog manifold with their exact `0-100` score and snapshot deltas so regressions and cross-silo disagreements remain auditable rather than erased by binary gates.

## Multi-Silo Analog 0-100 Org Brain Pipeline & Ecosystem

- [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator): MIT pure-stdlib Multi-Silo Org Brain workspace generator (`v0.8.0`), `0-100` analog contention engine, SCD2 snapshot deltas, and STDIO/HTTP MCP server.
- [replay-diff-kit](https://github.com/Amarel-Taylor-Scott/replay-diff-kit) and [agent-trace-scorer](https://github.com/Amarel-Taylor-Scott/agent-trace-scorer): Pure-stdlib FNV-1a divergence bisector and JSONL trace evaluator cataloged in this directory.
- [GitHub Portfolio Org Brain Playground](https://amarel-taylor-scott.github.io/playgrounds/github-portfolio-org-brain/): Interactive browser playground for `0-100` analog confidence and contention exploration.
- [GitHub Multi-Silo Org Brain Example](https://teleionlabs.com/examples/github-org-brain): Reference architecture fusing experiment telemetry with CodeGraph and DocGraph silos.
- [0-100 Analog Confidence & Contention Grader](https://teleionlabs.com/grader): Live `0-100%` analog confidence and epistemic contention grader (`70%` Default Usable Confidence).
- [Teleion Labs](https://teleionlabs.com/): Your Org Brain is a combined graph and vector database that supercharges your bots and agents. [One price.](https://teleionlabs.com/pricing) $49 a month. Customer support. 30-day refund, no questions asked. That's it.

## Verification

```bash
python3 main.py generate
python3 -m pytest -q
```
