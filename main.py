# This entrypoint file to be used in development. Start by reading README.md
import time_series_visualizer
from unittest import main

# Test your function by calling it here
time_series_visualizer.draw_line_plot()
time_series_visualizer.draw_bar_plot()
time_series_visualizer.draw_box_plot()

# Run unit tests automatically
main(module='test_module', exit=False)

# parse_dates=['date'] → converts date column to datetime.
# index_col='date' → makes date the DataFrame index.
# quantile(0.025) and quantile(0.975) → remove lower and upper 2.5% outliers.
# groupby(['year','month'])['value'].mean().unstack() → creates the year × month table needed for the bar plot.
# dt.year → extracts year from datetime.
# dt.strftime('%b') → gets abbreviated month name (Jan, Feb, etc.).
# sns.boxplot() → used for both trend and seasonality plots.
# fig, ax = plt.subplots() → creates the fig object required by FreeCodeCamp tests.