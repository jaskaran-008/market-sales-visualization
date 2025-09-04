import justpy as jp
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from pytz import utc

data = pd.read_csv("reliance_mart_sales.csv", parse_dates=['Date'])
data['Date'] = data['Date'].dt.date
day_average = data.groupby(['Date']).mean(numeric_only=True)

chart_def = """
{
  chart: {
    type: 'spline',
    backgroundColor: '#1e1e1e',
    style: { "color": "#FFFFFF" }
  },
  title: {
    text: 'Average Sales by Day',
    style: { "color": "#FFFFFF" }
  },
  xAxis: {
    labels: { style: { "color": "#FFFFFF" } },
    lineColor: '#FFFFFF',
    tickColor: '#FFFFFF'
  },
  yAxis: {
    title: {
      text: 'Average Sales',
      style: { "color": "#FFFFFF" }
    },
    labels: { style: { "color": "#FFFFFF" } },
    gridLineColor: '#444444'
  },
  tooltip: {
    backgroundColor: '#333333',
    style: { "color": "#FFFFFF" }
  },
  series: [{
    name: 'Average Sales',
    color: '#00E676',
    data: []
  }]
}
"""
def app():
    wp = jp.QuasarPage()
    wp.head_html = """
    <style>
        body {
            background-color: #000000 !important;
            color: #FFFFFF !important;
            min-height: 100vh;
            margin: 0;
        }
    </style>
    """

    # Heading
    h1 = jp.QDiv(
        a=wp, 
        text="Analysis of Market Sales",
        classes="text-h2 text-center text-white mt-6 mb-8"
    )

    # Subheading
    h2 = jp.QDiv(
        a=wp,
        classes="text-h5 text-center text-white mb-6"
    )

    # Chart container with margin
    chart_container = jp.Div(a=wp, classes="p-4 mt-8")

    hc = jp.HighCharts(a=chart_container, options=chart_def)
    hc.options.xAxis.categories = [d.strftime('%Y-%m-%d') for d in day_average.index]
    hc.options.series[0].data = [float(x) for x in day_average['Total_Sales']]

    return wp

jp.justpy(app)
