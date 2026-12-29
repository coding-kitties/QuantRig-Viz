"""Charts, tables and reports for QuantRig backtests."""

# Initialize the host models before importing views, even on a Viz-first import.
import investing_algorithm_framework.domain  # noqa: F401

from . import charts, reporting, tables
from .backtest_window_analysis import (
    analyze_backtest_windows, plot_backtest_windows, plot_window_correlation_matrix,
)
from .charts import *  # noqa: F403
from .markdown import (
    create_backtest_metrics_table, create_cross_study_metrics_table,
    create_markdown_table, create_trade_metrics_table, show_backtest_runs,
    show_backtest_summaries, show_study, show_trade_insights,
)
from .reporting import *  # noqa: F403
from .tables import *  # noqa: F403

__all__ = [
    *charts.__all__, *tables.__all__, *reporting.__all__,
    "analyze_backtest_windows", "plot_backtest_windows",
    "plot_window_correlation_matrix",
    "create_backtest_metrics_table", "create_cross_study_metrics_table",
    "create_markdown_table", "create_trade_metrics_table", "show_backtest_runs",
    "show_backtest_summaries", "show_study", "show_trade_insights",
]
