# Galaxy BenchOps

Can a model fill a Galaxy visualization's inputs from its declaration alone, or write a Vega-Lite chart for the
same request? BenchOps answers one request at a time, offline and cheaply, against a minimal Galaxy served from
pinned files. It measures the visualization XML and the galaxy-charts input contract, or the agent's Vega-Lite
tool. It does not measure an agent's loop, and it renders nothing to a screen.

The engine is agent-independent: cases, datasets, guards, grading, the runner and the reports. The agent under
test is reached through an adapter. `src/benchops/olit/` runs Orbit Lite's galaxy-ops operations from its
operations build directly against the bench's Galaxy, so what the model is shown, and how its answer is checked,
is the agent's own.

Python 3.12 or newer, Node 22 or newer, and a checkout of the agent under test.

```bash
pip install -e ".[dev]"                   # the bench, pytest, black and ruff
npm install                               # the bench's Galaxy, pinned by package-lock.json
export OLIT_ROOT=~/orbit/browser          # the agent under test, already built
export JETSTREAM2_KEY=...                 # whatever key the model's provider needs

make check                                # lint and the test suite
python3 src/benchops/run.py --plugin kepler --model js2-gpt-oss-120b
python3 src/benchops/report.py artifacts/snapshots/<run>.jsonl.gz
```

`run.py --help` lists the plugins, help variants, operation sets and repeats a run takes, and
`models.json` the models it can call. A run writes its raw output to `records/` and a snapshot to
`artifacts/snapshots/`, which is what every report reads. Reading a recorded run needs
none of the above: see "Reading recorded runs" below.

`evals/README.md` describes the cases, the help variants and the Vega-Lite tool designs.

## Dependencies

Three kinds, kept apart on purpose.

**BenchOps' own.** Python: the standard library only. Node: `happy-dom` and `galaxy-charts-xml-parser`, declared
in `package.json` and used by the bench's Galaxy (`src/benchops/galaxy_api.mjs`) to serve the pinned plugin XMLs.
Both are pinned to the versions the agent checkout resolved when this repository was extracted, so the bench
parses an XML exactly as it did then. Re-check them when the agent upgrades its own.

**The agent under test**, reached through `OLIT_ROOT`, which names its checkout. From it come the operations
build (`dist/operations.mjs`, written by `npm run build:session`), `@galaxyproject/galaxy-ops` behind it, the
provider registry that `--describe` publishes and that resolves a model's endpoint and key variable, and the
bundler used to build an operation from the checkout's sources. These are dependencies on the software being
evaluated. Pinning them here would mean testing a copy of the agent rather than the agent.

**Deliberately shared with the agent.** `vega` and `vega-lite` are resolved from `$OLIT_ROOT/node_modules`,
because a reference chart is drawn with the same libraries the operation under test compiles with. A separate
copy here would make a version skew between them look like a grading difference.

A run refuses to start while either checkout differs from its commit, and records both commits, the versions it
ran with and the hash of every file it read.

## Reading recorded runs

`benchops.api` is the public interface: a recorded run and the statistics over it, with no agent checkout, no
Node, no bench data and no model needed.

```python
from benchops import api

run = api.Run("artifacts/snapshots/<run>.jsonl.gz")
rates = api.pass_rates(run)
rows = list(api.summarize(run.records, api.VARIANTS))
```

A snapshot is gzipped JSON lines: a first line `{"meta": ...}` and one line per case. `meta["format"]` states the
shape of the file, currently `1`. A snapshot written before that field existed carries none and is read as `1`.
Everything outside `benchops.api` is internal and may change in any release.

## Layout

```
src/benchops/      the engine: run.py, report.py, grading.py, stats.py, the bench's Galaxy
                   (galaxy_api.mjs, galaxy.py), the agent adapter (olit/) and api.py
  _env/            the agent under test: its checkout, its description, its model endpoints
  templates/       bench.html, the page report.py --chart fills in
evals/             the cases, guards, pinned XMLs and datasets, one folder per plugin
operations/        operation sets a run uses in place of the agent's own
artifacts/         snapshots/, one per run, and charts/ built from them
tests/             the engine's tests
models.json        the models a run can call
records/           local only, never committed: raw run output and generated datasets
build/operations/  local only: an operation set built from the checkout for one run
```
