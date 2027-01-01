![QuantRigViz_ — stacked ceramic tiles showing candlesticks, a bar chart, an equity curve, a heatmap, and a comparison table](static/features/hero-light.svg)

[![Test](https://github.com/coding-kitties/QuantRig-Viz/actions/workflows/test.yml/badge.svg)](https://github.com/coding-kitties/QuantRig-Viz/actions/workflows/test.yml)
[![Build](https://github.com/coding-kitties/QuantRig-Viz/actions/workflows/build.yml/badge.svg)](https://github.com/coding-kitties/QuantRig-Viz/actions/workflows/build.yml)

QuantRigViz is an extension of QuantRig and QuantRig-rs, providing interactive charts, sortable tables and HTML reports for backtests. Compare
strategies across windows, inspect trades and orders, or explore drawdowns,
rolling risk and recorded Monte Carlo results.

QuantRigViz natively works with QuantRig, QuantRig-rs or .obtf files.

## Forum

Join the discussion and ask questions about QuantRigViz on our forum.

[![Join the QuantRig forum on Finterion — current member count](https://finterion.com/api/forum-badge.svg)](https://finterion.com/community/forum)

## Sponsors, Infrastructure Partners and Data Providers

[![Sponsors / Infrastructure partners — Finterion supports QuantRig open-source development.](static/sponsors/finterion-console-credit.png)](https://finterion.com)

[![Become QuantRig's first data partner. Provide historical or real-time market data. Get in touch on the forum.](static/sponsors/data-provider-invitation.svg)](https://finterion.com/community/forum)

## Features

- Works natively with QuantRig and `.obtf` files
- Chart Types
  - Equity Charts
  - Drawdown Charts
  - Return Heatmap Charts
  - Rolling Sharpe Charts
  - Rolling Volatility Charts
  - Backtest Tables

- [Interactive charts for visualizing backtest results](#interactive-charts)
- [Sortable tables for comparing strategies](#sortable-tables)
- [HTML reports for sharing and reviewing backtests](#html-reports)
- [Support for QuantRig and `.obtf` files](#quantrig-and-open-backtest-files)
- [Analysis of returns, risk metrics, and drawdowns](#returns-risk-and-drawdowns)
- [Monte Carlo simulations for robustness checks](#monte-carlo-robustness-checks)

## QuantRig Index and Open Backtest Files

```python
# Given that you have a directory of `.obtf` files, # You can create a BacktestIndex to summarize them.
from quantrig import BacktestIndex
from quantrigviz import backtest_table, drawdown_chart

# Load the .obtf files into the index
index = BacktestIndex("path/to/obtf/files")

# Create the backtest table
table = backtest_table(
    backtests=index,
    study="in-sample",
    window_name="2025 H1",
    metrics=["cagr", "max_drawdown"],
    sort_by="cagr",
    ascending=False
)
table.show()

# Create the drawdown chart
chart = drawdown_chart(
    backtests=index,
    study="in-sample",
    window_name="2025 H1"
)
chart.show()
```

### Interactive charts

Compare three strategies against buying and holding BTC before costs.
The upper panel tracks equity. The lower panel shows how far each
strategy fell from its previous peak.

![Three strategy equity curves and BTC/EUR with linked drawdowns](examples/chart_and_tables/previews/comparison.png)

To see where a strategy entered and exited, inspect its trades alongside
the BTC/EUR candles and exponential moving average (EMA).

![BTC/EUR candles, EMA and trade markers](examples/chart_and_tables/previews/candles.png)

The previews are static. Open the BTC/EUR notebook to interact with the charts.

[Executed notebook](examples/chart_and_tables/demo.ipynb) ·
[All 32 previews](examples/chart_and_tables/previews/) ·
[Run it locally](#run-the-notebook)

Three strategies trade BTC/EUR across three independent half-year windows
from January 2025 through June 2026. Each run starts with EUR 10,000 and
charges 0.25% per fill. These are in-sample backtests, not live results.

### Sortable tables

In the notebook, sort by annualized return (CAGR), then by maximum drawdown.
Does the strategy with the highest return also have the smallest decline?

![Strategy summary with buy-and-hold benchmark](examples/chart_and_tables/previews/summary.png)

Select a window to see its recorded run metrics:
[2025 H1](examples/chart_and_tables/previews/2025-h1.png) ·
[2025 H2](examples/chart_and_tables/previews/2025-h2.png) ·
[2026 H1](examples/chart_and_tables/previews/2026-h1.png).

### HTML reports

Save a QuantRig backtest as an HTML report to review in a browser or share
with a teammate. Starting with a completed `backtest` object:

```python
from quantrig_viz import BacktestReport

BacktestReport(backtest=backtest).save("backtest.html")
```

### QuantRig and Open Backtest files

Open a directory of saved `.obtf` files without rerunning the strategies.
Display the summary in Jupyter and export just the interactive drawdown chart
as standalone HTML.

```python
from quantrig import BacktestIndex
from quantrig_viz import backtest_table, drawdown_chart

index = BacktestIndex.open("/path/to/backtests")
backtest_table(index).display_in_jupyter()
drawdown_chart(index).save("drawdowns.html")
```

With the framework revision pinned in [Install](#install), use
`from investing_algorithm_framework import BacktestIndex` for the first line.
After running the [offline demo](#offline-demo-and-tests), try
`examples/chart_and_tables/output/backtests` from the repository root.

### Returns, risk and drawdowns

Use the monthly heatmap to find losing months, then check whether volatility
rose or risk-adjusted returns fell during the same period.

| Monthly returns | Rolling Sharpe, Sortino and volatility |
| --- | --- |
| ![Monthly return heatmap](examples/chart_and_tables/previews/monthly.png) | ![Rolling risk panels](examples/chart_and_tables/previews/risk.png) |
| **Net returns by window** | **Drawdown from the previous peak** |
| ![Strategy returns in each half-year](examples/chart_and_tables/previews/window-returns.png) | ![Drawdown over time](examples/chart_and_tables/previews/drawdown.png) |

### Monte Carlo robustness checks

How much did the order of price moves matter? The notebook reruns a strategy
on five seeded permutations of the BTC/EUR candles. The histogram shows
how the net returns vary across those runs.

![Distribution of net returns across five Monte Carlo permutations](examples/chart_and_tables/previews/permutations.png)

Five permutations illustrate the comparison, not statistical significance.

## BTC/EUR notebook gallery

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
