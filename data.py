"""ML Experiment Tracking & MLOps Directory - curated registry.

A catalog of MLOps tooling: experiment trackers, model registries / serving,
pipeline & workflow orchestrators, and data/model versioning. Entries are public
projects/products catalogued with links - no third-party code is vendored here.

Each entry records: name, vendor, category, whether it is open-source and/or
self-hostable, license, a short note, and a link. Specs reflect public info at
time of writing - verify against the source. Curation is best-effort and
community-correctable via PRs; if a license is uncertain, the entry is omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    tracking = "tracking"
    registry_serving = "registry_serving"
    pipeline_orchestration = "pipeline_orchestration"
    data_version = "data_version"

    @property
    def label(self) -> str:
        return {
            "tracking": "Experiment Tracking",
            "registry_serving": "Model Registry & Serving",
            "pipeline_orchestration": "Pipeline & Workflow Orchestration",
            "data_version": "Data / Model Versioning",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    vendor: str
    category: Category
    license: str               # "proprietary" for closed SaaS
    open_source: bool = False
    self_host: bool = False
    note: str = ""
    repo: str = ""
    homepage: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry - curated, public MLOps tools (links only; no code vendored).
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Experiment tracking ---
    Tool("MLflow", "MLflow (LF AI & Data)", Category.tracking, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/mlflow/mlflow",
         note="The de-facto open-source platform: tracking, models, registry, evals.",
         tags=("standard", "registry")),
    Tool("Weights & Biases", "Weights & Biases", Category.tracking, "proprietary",
         note="Popular SaaS for experiment tracking, sweeps, and reports (free tier).",
         homepage="https://wandb.ai", tags=("saas", "sweeps")),
    Tool("Neptune.ai", "Neptune", Category.tracking, "proprietary",
         note="Experiment tracker built for large-scale/foundation-model training.",
         homepage="https://neptune.ai", tags=("saas", "scale")),
    Tool("Comet", "Comet", Category.tracking, "proprietary",
         note="Experiment management + model monitoring (free tier).",
         homepage="https://www.comet.com", tags=("saas", "monitoring")),
    Tool("ClearML", "ClearML", Category.tracking, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/clearml/clearml",
         note="Open-source MLOps suite: tracking, orchestration, data mgmt.",
         tags=("suite", "self-host")),
    Tool("Aim", "Aim", Category.tracking, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/aimhubio/aim",
         note="Open-source experiment tracker with a fast UI for many runs.",
         tags=("open-source", "ui")),
    Tool("Sacred", "IDSIA", Category.tracking, "MIT",
         open_source=True, self_host=True, repo="https://github.com/IDSIA/sacred",
         note="Lightweight tool to configure, organize, and reproduce experiments.",
         tags=("lightweight", "config")),
    Tool("Guild AI", "Guild AI", Category.tracking, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/guildai/guildai",
         note="Experiment tracking + tuning without code changes.",
         tags=("cli", "tuning")),
    Tool("TensorBoard", "Google", Category.tracking, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/tensorflow/tensorboard",
         note="Classic visualization toolkit for metrics, graphs, and embeddings.",
         tags=("visualization", "classic")),
    Tool("Determined", "Determined AI (HPE)", Category.tracking, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/determined-ai/determined",
         note="Open-source deep-learning training platform with tracking + HPO.",
         tags=("training-platform", "hpo")),
    Tool("replay-diff-kit", "Amarel Taylor Scott", Category.tracking, "MIT",
         open_source=True, self_host=True, repo="https://github.com/Amarel-Taylor-Scott/replay-diff-kit",
         note="Pure-stdlib deterministic run replay debugger, FNV-1a state-hash divergence bisector, and JSON snapshot delta viewer.",
         tags=("replay", "bisect", "deterministic", "snapshots")),
    Tool("agent-trace-scorer", "Amarel Taylor Scott", Category.tracking, "MIT",
         open_source=True, self_host=True, repo="https://github.com/Amarel-Taylor-Scott/agent-trace-scorer",
         note="Zero-dependency JSONL experiment and agent trace evaluator measuring step success rate, duplicate-loop waste, and latency.",
         tags=("traces", "jsonl", "evaluation", "stdlib")),

    # --- Model registry & serving ---
    Tool("BentoML", "BentoML", Category.registry_serving, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/bentoml/BentoML",
         note="Build, package, and serve models/AI apps as production services.",
         tags=("serving", "packaging")),
    Tool("KServe", "KServe (CNCF)", Category.registry_serving, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/kserve/kserve",
         note="Standardized model inference on Kubernetes.",
         tags=("kubernetes", "inference")),
    Tool("MLServer", "Seldon", Category.registry_serving, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/SeldonIO/MLServer",
         note="Python inference server (KServe/V2 protocol, multi-model).",
         tags=("inference", "v2-protocol")),

    # --- Pipeline & workflow orchestration ---
    Tool("Kubeflow", "Kubeflow (CNCF)", Category.pipeline_orchestration, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/kubeflow/kubeflow",
         note="ML toolkit/pipelines for Kubernetes.",
         tags=("kubernetes", "pipelines")),
    Tool("Flyte", "Union.ai (LF AI & Data)", Category.pipeline_orchestration, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/flyteorg/flyte",
         note="Scalable, typed workflow orchestration for ML/data.",
         tags=("typed", "kubernetes")),
    Tool("Metaflow", "Netflix / Outerbounds", Category.pipeline_orchestration, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/Netflix/metaflow",
         note="Human-friendly framework for real-life ML/data workflows.",
         tags=("pythonic", "scale")),
    Tool("ZenML", "ZenML", Category.pipeline_orchestration, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/zenml-io/zenml",
         note="Portable MLOps pipelines that run on any stack.",
         tags=("portable", "stacks")),
    Tool("Dagster", "Dagster Labs", Category.pipeline_orchestration, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/dagster-io/dagster",
         note="Asset-oriented data/ML orchestrator with strong observability.",
         tags=("assets", "data")),
    Tool("Prefect", "Prefect", Category.pipeline_orchestration, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/PrefectHQ/prefect",
         note="Pythonic workflow orchestration for data/ML.",
         tags=("pythonic", "flows")),
    Tool("Apache Airflow", "Apache Software Foundation", Category.pipeline_orchestration, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/apache/airflow",
         note="Battle-tested platform to author/schedule/monitor workflows.",
         tags=("dags", "classic")),
    Tool("Polyaxon", "Polyaxon", Category.pipeline_orchestration, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/polyaxon/polyaxon",
         note="Platform for reproducible/scalable ML + orchestration.",
         tags=("kubernetes", "reproducible")),

    # --- Data / model versioning ---
    Tool("DVC", "Iterative", Category.data_version, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/iterative/dvc",
         note="Git-like data and model versioning + pipelines.",
         tags=("git-for-data", "pipelines")),
    Tool("lakeFS", "Treeverse", Category.data_version, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/treeverse/lakeFS",
         note="Git-like version control over object-storage data lakes.",
         tags=("data-lake", "branching")),
    Tool("Pachyderm", "Pachyderm (HPE)", Category.data_version, "Apache-2.0",
         open_source=True, self_host=True, repo="https://github.com/pachyderm/pachyderm",
         note="Data-driven pipelines with data versioning/lineage.",
         tags=("lineage", "pipelines")),
    Tool("org-brain-generator", "Amarel Taylor Scott", Category.data_version, "MIT",
         open_source=True, self_host=True, repo="https://github.com/Amarel-Taylor-Scott/org-brain-generator/",
         note="Pure-stdlib SCD2 snapshot delta, RFC 8785 JCS bi-temporal vault versioning, and 0-100 analog Org Brain MCP server.",
         tags=("scd2", "bitemporal", "jcs", "mcp")),
]
