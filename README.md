# QuantRig VIZ

[![Test](https://github.com/coding-kitties/QuantRig-Viz/actions/workflows/test.yml/badge.svg)](https://github.com/coding-kitties/QuantRig-Viz/actions/workflows/test.yml)
[![Build](https://github.com/coding-kitties/QuantRig-Viz/actions/workflows/build.yml/badge.svg)](https://github.com/coding-kitties/QuantRig-Viz/actions/workflows/build.yml)

Interactive charts, sortable tables and HTML reports for backtests. Compare
strategies across windows, inspect trades and orders, or explore drawdowns,
rolling risk and recorded Monte Carlo results.

## BTC/EUR notebook gallery

[Executed notebook](examples/chart_and_tables/demo.ipynb) ·
[All 32 previews](examples/chart_and_tables/previews/) ·
[Run it locally](#run-the-notebook)

Three strategies trade BTC/EUR across three independent half-year windows
from January 2025 through June 2026. Each run starts with EUR 10,000 and
charges 0.25% per fill. These are in-sample backtests, not live results.

### Compare equity and drawdown

The upper panel compares three strategies with buying and holding BTC before
costs. The lower panel shows each curve's decline from its previous peak.

![Three strategy equity curves and BTC/EUR with linked drawdowns](examples/chart_and_tables/previews/comparison.png)

### Inspect returns and risk

| Monthly returns | Rolling Sharpe, Sortino and volatility |
| --- | --- |
| ![Monthly return heatmap](examples/chart_and_tables/previews/monthly.png) | ![Rolling risk panels](examples/chart_and_tables/previews/risk.png) |
| **Trade activity and EMA** | **Net returns by window** |
| ![BTC candles, EMA and trade markers](examples/chart_and_tables/previews/candles.png) | ![Strategy returns in each half-year](examples/chart_and_tables/previews/window-returns.png) |

### Compare the numbers

![Strategy summary with buy-and-hold benchmark](examples/chart_and_tables/previews/summary.png)

Select a window to see its recorded run metrics:
[2025 H1](examples/chart_and_tables/previews/2025-h1.png) ·
[2025 H2](examples/chart_and_tables/previews/2025-h2.png) ·
[2026 H1](examples/chart_and_tables/previews/2026-h1.png).

<details>
<summary>More charts and tables</summary>

| Explore | Previews |
| --- | --- |
| Inputs and runs | [Coverage](examples/chart_and_tables/previews/coverage.png), [missing candles](examples/chart_and_tables/previews/gaps.png), [nine runs](examples/chart_and_tables/previews/runs.png) |
| Equity | [Single strategy](examples/chart_and_tables/previews/equity.png), [with drawdown](examples/chart_and_tables/previews/equity-drawdown.png), [multiple strategies](examples/chart_and_tables/previews/strategies.png), [drawdown](examples/chart_and_tables/previews/drawdown.png) |
| Windows | [Timeline](examples/chart_and_tables/previews/timeline.png), [equity](examples/chart_and_tables/previews/windows.png), [equity and drawdown](examples/chart_and_tables/previews/window-drawdowns.png), [single-asset correlation](examples/chart_and_tables/previews/correlation.png) |
| Returns | [Total](examples/chart_and_tables/previews/total-returns.png), [calendar](examples/chart_and_tables/previews/calendar.png), [yearly](examples/chart_and_tables/previews/yearly.png), [distribution](examples/chart_and_tables/previews/distribution.png) |
| Rolling metrics | [Sharpe](examples/chart_and_tables/previews/sharpe.png), [Sortino](examples/chart_and_tables/previews/sortino.png), [volatility](examples/chart_and_tables/previews/volatility.png) |
| Portfolio | [Cash](examples/chart_and_tables/previews/cash.png), [allocation](examples/chart_and_tables/previews/allocation.png), [exposure](examples/chart_and_tables/previews/exposure.png), [contribution](examples/chart_and_tables/previews/contribution.png) |
| Monte Carlo | [Five seeded permutations](examples/chart_and_tables/previews/permutations.png) illustrate the chart, not statistical significance. |

</details>

## Install

Use Python 3.10+ in a virtual environment. This first Python release is a plugin:
it uses the Investing Algorithm Framework's backtest models, metrics and `.obtf`
reader. Install the compatible host alongside Viz. From this checkout:

```sh
python -m pip install "investing-algorithm-framework @ git+https://github.com/coding-kitties/investing-algorithm-framework.git@7ecd6696d7f3a7bceecb806f86bb3428bf990de9" ".[notebook]"
```

If your framework installation already includes QuantRig VIZ, use that version
instead. Native Rust support is not included. Results from another engine must
first be readable by the host.

## Run the notebook

After installation, run these commands from the checkout (tested on Python 3.12):

```sh
python -m pip install jupyterlab pyindicators==0.22.0
python -m jupyter lab examples/chart_and_tables/demo.ipynb
```

The notebook includes interactive outputs. If GitHub cannot preview the file,
open it locally and run all cells. The first run downloads public Bitvavo
candles. Later runs reuse the cache under `examples/chart_and_tables/output/`.
The notebook lists missing candles and fills gaps for backtesting only; candle
charts show the original observations.

## Explore Open Backtest files in Jupyter

QuantRig opens the index for a directory of saved `.obtf` backtests.
QuantRig VIZ displays the summary in your notebook and saves an interactive
drawdown chart as standalone HTML. No strategy rerun is needed.

The example uses the `quantrig` package name. With the framework revision
pinned above, use `from investing_algorithm_framework import BacktestIndex`
for the first line instead.

```python
from quantrig import BacktestIndex
from quantrig_viz import backtest_table, drawdown_chart

index = BacktestIndex.open("/path/to/backtests")
backtest_table(index).display_in_jupyter()
drawdown_chart(index).save("drawdowns.html")
```

To try this with the offline demo, replace `/path/to/backtests` with
`examples/chart_and_tables/output/backtests` from the repository root.

## Offline demo and tests

```sh
python -m examples.chart_and_tables.demo --no-browser
python -m pip install -e ".[test]"
python -m pytest -q
```

Open `examples/chart_and_tables/output/gallery.html`. The demo uses synthetic
data, not actual investment results. Node.js enables the dashboard JavaScript
tests. Rendering uses [Finterion Charts](https://pypi.org/project/finterion-charts/).

## Releases

Pushes and pull requests run tests and build the wheel and source distribution.
To release, configure a [PyPI trusted publisher](https://docs.pypi.org/trusted-publishers/)
for `coding-kitties/QuantRig-Viz`, workflow `publish.yml`, environment `pypi`.
Publish a GitHub release tagged `v` plus the version in `pyproject.toml`
(for example `v0.1.0`). The publish workflow repeats both checks and uploads
the verified artifacts only if the tag matches. No API token is required.

## Origin

Extracted from [Investing Algorithm Framework](https://github.com/coding-kitties/investing-algorithm-framework/tree/7ecd6696d7f3a7bceecb806f86bb3428bf990de9)
under the [Apache License 2.0](LICENSE). Imports, report assets and example
paths have been adapted for this package.
