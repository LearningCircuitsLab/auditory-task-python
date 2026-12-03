"""
The online plot: shown in the village GUI while a mouse does the task, and
updated after every trial. It is drawn by lecilab_behavior_analysis
(plots/online.py, OnlineSessionFigure), made to be cheap on the Raspberry Pi:
the figure is made once and each update only reads the new trials.
See Task_Logic.md (section "The online plot").
"""

import pandas as pd
from matplotlib import pyplot as plt
from village.custom_classes.online_plot_base import OnlinePlotBase

try:
    from lecilab_behavior_analysis.plots.online import OnlineSessionFigure
except ImportError:  # an older lecilab_behavior_analysis, without the online plot
    OnlineSessionFigure = None


class OnlinePlot(OnlinePlotBase):
    def __init__(self) -> None:
        super().__init__()
        self.online = None

    def create_figure_and_axes(self) -> None:
        if OnlineSessionFigure is None:
            self.fig, ax = plt.subplots(figsize=(10, 3))
            ax.set_axis_off()
            ax.text(
                0.5, 0.5,
                "This version of lecilab_behavior_analysis has no online plot:\n"
                "update it (pip install -U from its main branch) to see it",
                ha="center", va="center",
            )  # fmt: skip
            return
        self.online = OnlineSessionFigure(figsize=(16, 7))
        self.fig = self.online.fig

    def update_plot(self, df: pd.DataFrame) -> None:
        if self.online is not None:
            self.online.update(df)
