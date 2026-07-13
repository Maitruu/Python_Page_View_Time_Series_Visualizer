import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
import time_series_visualizer

register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)

# Question:
# Use Pandas to import the data from "fcc-forum-pageviews.csv".
# Set the index to the date column.

df = pd.read_csv(
    "fcc-forum-pageviews.csv",
    parse_dates=['date'],
    index_col='date'
)

# Question:
# Clean the data by filtering out days when the page views were
# in the top 2.5% of the dataset or bottom 2.5% of the dataset.

df = df[
    (df['value'] >= df['value'].quantile(0.025))
    &
    (df['value'] <= df['value'].quantile(0.975))
]
# print(type(time_series_visualizer.df.count(numeric_only=True)))
def draw_line_plot():

    # Question:
    # Create a draw_line_plot function that uses Matplotlib to draw a line chart.
    # Title:
    # Daily freeCodeCamp Forum Page Views 5/2016-12/2019
    #
    # X-axis label:
    # Date
    #
    # Y-axis label:
    # Page Views

    fig, ax = plt.subplots(figsize=(15, 5))

    ax.plot(df.index, df['value'], color='red')

    ax.set_title(
        'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'
    )

    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig


def draw_bar_plot():

    # Question:
    # Create a draw_bar_plot function that draws a bar chart.
    # Show average daily page views for each month grouped by year.
    #
    # Legend title:
    # Months
    #
    # X-axis label:
    # Years
    #
    # Y-axis label:
    # Average Page Views

    # Copy and modify data for monthly bar plot

    df_bar = df.copy()

    # Extract year
    df_bar['year'] = df_bar.index.year

    # Extract month name
    df_bar['month'] = df_bar.index.month_name()

    # Calculate average page views grouped by year and month

    df_bar = df_bar.groupby(
        ['year', 'month']
    )['value'].mean().unstack()

    # Reorder months

    month_order = [
        'January',
        'February',
        'March',
        'April',
        'May',
        'June',
        'July',
        'August',
        'September',
        'October',
        'November',
        'December'
    ]

    df_bar = df_bar[month_order]

    # Draw bar plot

    fig = df_bar.plot(
        kind='bar',
        figsize=(10, 8)
    ).figure

    plt.xlabel('Years')
    plt.ylabel('Average Page Views')

    plt.legend(title='Months')

    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig


def draw_box_plot():

    # Question:
    # Create a draw_box_plot function that uses Seaborn to draw
    # two adjacent box plots.
    #
    # First chart title:
    # Year-wise Box Plot (Trend)
    #
    # Second chart title:
    # Month-wise Box Plot (Seasonality)
    #
    # Make sure month labels start with Jan.

    # Prepare data for box plots

    df_box = df.copy()

    df_box.reset_index(inplace=True)

    df_box['year'] = df_box['date'].dt.year

    df_box['month'] = df_box['date'].dt.strftime('%b')

    month_order = [
        'Jan',
        'Feb',
        'Mar',
        'Apr',
        'May',
        'Jun',
        'Jul',
        'Aug',
        'Sep',
        'Oct',
        'Nov',
        'Dec'
    ]

    # Draw box plots

    fig, axes = plt.subplots(
        1,
        2,
        figsize=(20, 8)
    )

    # Question:
    # Create Year-wise Box Plot (Trend)

    sns.boxplot(
        data=df_box,
        x='year',
        y='value',
        ax=axes[0]
    )

    axes[0].set_title(
        'Year-wise Box Plot (Trend)'
    )

    axes[0].set_xlabel('Year')

    axes[0].set_ylabel('Page Views')

    # Question:
    # Create Month-wise Box Plot (Seasonality)

    sns.boxplot(
        data=df_box,
        x='month',
        y='value',
        order=month_order,
        ax=axes[1]
    )

    axes[1].set_title(
        'Month-wise Box Plot (Seasonality)'
    )

    axes[1].set_xlabel('Month')

    axes[1].set_ylabel('Page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig