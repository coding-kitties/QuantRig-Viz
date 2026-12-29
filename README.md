# QuantRig VIZ

Interactive charts, sortable tables and HTML reports for backtests. Compare
strategies across windows, inspect trades and orders, or explore drawdowns,
rolling risk and recorded Monte Carlo results.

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

## Explore a backtest

```python
from investing_algorithm_framework import BacktestIndex
from quantrig_viz import backtest_table, drawdown_chart

index = BacktestIndex.open("/path/to/backtests")
backtest_table(index).display_in_jupyter()
drawdown_chart(index).save("drawdowns.html")
```

Charts also support `.display_in_jupyter()` for inline output.
Summary tables can use index rows alone; detailed charts require the underlying
histories. Missing observations are not zero returns. Supply OHLCV separately
for candle charts.

## Offline demo and tests

```sh
python -m examples.chart_and_tables.demo --no-browser
python -m pip install -e ".[test]"
python -m pytest -q
```

Open `examples/chart_and_tables/output/gallery.html`. The demo uses synthetic
data, not actual investment results. Node.js enables the dashboard JavaScript
tests. Rendering uses [Finterion Charts](https://pypi.org/project/finterion-charts/).

## Origin

Extracted from [Investing Algorithm Framework](https://github.com/coding-kitties/investing-algorithm-framework/tree/7ecd6696d7f3a7bceecb806f86bb3428bf990de9)
under the [Apache License 2.0](LICENSE). Imports, report assets and example
paths have been adapted for this package.
