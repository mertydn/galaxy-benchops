"""The public interface of Galaxy BenchOps: reading a recorded run and the statistics over it.

Everything here works from a snapshot alone. It needs no agent checkout, no Node, no bench data and
no model, so a reporting tool can depend on BenchOps without being able to run a bench:

    from benchops import api

    run = api.Run("artifacts/snapshots/<run>.jsonl.gz")
    rates = api.pass_rates(run)
    rows = list(api.summarize(run.records, api.VARIANTS))

A snapshot is JSON lines, gzipped: a first line `{"meta": ...}` and one line per case. `meta`
carries `format`, the shape of the file, which is 1, and which a snapshot written before that field
existed does not carry and is read as 1. A change to the shape raises it.

The names below are the supported surface. Everything else in this package is internal and may
change in any release.
"""

from benchops.report import Run, configuration, paired, pass_rates, ratio, setup
from benchops.run import SNAPSHOT_FORMAT, VARIANTS
from benchops.stats import cluster_interval, clustered, rate, summarize, underlying, unsupported

__all__ = [
    # A recorded run and what it was
    "Run",
    "configuration",
    "setup",
    "SNAPSHOT_FORMAT",
    "VARIANTS",
    # Rates over its cases
    "pass_rates",
    "paired",
    "ratio",
    "rate",
    "summarize",
    # Clustered intervals over the underlying cases
    "clustered",
    "cluster_interval",
    "underlying",
    "unsupported",
]
