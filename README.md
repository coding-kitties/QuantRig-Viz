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

- [Works natively with QuantRig and `.obtf` files](#works-natively-with-quantrig-and-obtf-files)
- [Chart Types](#chart-types)
  - [Equity Charts](#equity-charts)
  - [Drawdown Charts](#drawdown-charts)
  - [Return Heatmap Charts](#return-heatmap-charts)
  - [Rolling Sharpe Charts](#rolling-sharpe-charts)
  - [Rolling Volatility Charts](#rolling-volatility-charts)
  - [Backtest Tables](#backtest-tables)

[Install](#install) · [Run the notebook](#run-the-notebook) · [Browse the gallery](#btceur-notebook-gallery)

## Works natively with QuantRig and `.obtf` files

Use the index returned by QuantRig's `app.run_backtest()` or open saved
`.obtf` files without rerunning the strategies. This Jupyter example uses
the [notebook](#run-the-notebook) output from the repository root and the
framework version in [Install](#install). For the `quantrig` package, use
`from quantrig import BacktestIndex` instead.

```python
from investing_algorithm_framework import BacktestIndex
from quantrig_viz import create_equity_drawdown_chart

index = BacktestIndex.open("examples/chart_and_tables/output/notebook/half_years/backtests")
window = "2025 H1"

chart = create_equity_drawdown_chart(
    backtests=index, engine="vector", window_name=window,
)
chart.display_in_jupyter()
```

![Three strategy equity curves and BTC/EUR with linked drawdowns](examples/chart_and_tables/previews/comparison.png)

## Chart Types

Each example uses `index` and `window` from the [setup above](#works-natively-with-quantrig-and-obtf-files).
Replace them with your own backtest directory and window name. The static
previews come from the [BTC/EUR notebook](examples/chart_and_tables/demo.ipynb),
which also supplies a buy-and-hold benchmark where shown.

### Equity Charts

Compare how the portfolio value of each strategy changed over the same window.

```python
from quantrig_viz import create_equity_chart

chart = create_equity_chart(
    backtests=index, engine="vector", window_name=window,
)
chart.display_in_jupyter()
```

![Equity curves for three BTC/EUR strategies](examples/chart_and_tables/previews/strategies.png)

### Drawdown Charts

See how far a strategy fell below its previous peak and when it recovered.

```python
from quantrig_viz import create_drawdown_chart

chart = create_drawdown_chart(
    backtest=index.first(), engine="vector", window_name=window,
)
chart.display_in_jupyter()
```

![Drawdown from the previous equity peak](examples/chart_and_tables/previews/drawdown.png)

### Return Heatmap Charts

Compare monthly gains and losses across strategies.

```python
from quantrig_viz import create_monthly_returns_chart

chart = create_monthly_returns_chart(
    backtests=index, engine="vector", kind="heatmap",
)
chart.display_in_jupyter()
```

![Monthly returns by strategy](examples/chart_and_tables/previews/monthly.png)

### Rolling Sharpe Charts

Compare how each strategy's risk-adjusted returns changed during the window.

```python
from quantrig_viz import create_rolling_sharpe_chart

chart = create_rolling_sharpe_chart(
    backtests=index, engine="vector", window_name=window,
)
chart.display_in_jupyter()
```

![Rolling Sharpe ratios by strategy](examples/chart_and_tables/previews/sharpe.png)

### Rolling Volatility Charts

Identify periods when returns became more or less variable.

```python
from quantrig_viz import create_rolling_volatility_chart

chart = create_rolling_volatility_chart(backtests=index, engine="vector")
chart.display_in_jupyter()
```

![Rolling volatility by strategy](examples/chart_and_tables/previews/volatility.png)

### Backtest Tables

In the notebook, sort by annualized return (CAGR), then by maximum drawdown.
Does the strategy with the highest return also have the smallest decline?

```python
from quantrig_viz import backtest_table

table = backtest_table(
    backtests=index, engine="vector", level="summary", precision=2,
)
table.display_in_jupyter()
```

In a Python script, use `table.show()` to open the interactive table in a
browser, or `table.display()` to print it in the terminal. The browser view
uses the bundled offline renderer; terminal output includes any metric
coverage annotations.

![Strategy summary with buy-and-hold benchmark](examples/chart_and_tables/previews/summary.png)

Select a window to see its recorded run metrics:
[2025 H1](examples/chart_and_tables/previews/2025-h1.png) ·
[2025 H2](examples/chart_and_tables/previews/2025-h2.png) ·
[2026 H1](examples/chart_and_tables/previews/2026-h1.png).

## BTC/EUR notebook gallery

[Executed notebook](examples/chart_and_tables/demo.ipynb) ·
[All 32 previews](examples/chart_and_tables/previews/) ·
[Run it locally](#run-the-notebook)

Three strategies trade BTC/EUR across three independent half-year windows
from January 2025 through June 2026. Each run starts with EUR 10,000 and
charges 0.25% per fill. These are in-sample backtests, not live results.

### HTML reports

Save a QuantRig backtest as an HTML report to review in a browser or share
with a teammate. Starting with a completed `backtest` object:

```python
from quantrig_viz import BacktestReport

BacktestReport(backtest=backtest).save("backtest.html")
```

### Trades, returns and risk

![BTC/EUR candles, EMA and trade markers](examples/chart_and_tables/previews/candles.png)

| Net returns by window | Rolling Sharpe, Sortino and volatility |
| --- | --- |
| ![Strategy returns in each half-year](examples/chart_and_tables/previews/window-returns.png) | ![Rolling risk panels](examples/chart_and_tables/previews/risk.png) |

### Monte Carlo robustness checks

How much did the order of price moves matter? The notebook reruns a strategy
on five seeded permutations of the BTC/EUR candles. The histogram shows
how the net returns vary across those runs.

![Distribution of net returns across five Monte Carlo permutations](examples/chart_and_tables/previews/permutations.png)

Five permutations illustrate the comparison, not statistical significance.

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
