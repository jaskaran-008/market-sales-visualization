import justpy as jp
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from pytz import utc

data = pd.read_csv("reliance_mart_sales.csv", parse_dates=['Date'])
data['Month'] = data['Date'].dt.strftime('%Y-%m')
month_average = data.groupby(['Month']).mean(numeric_only=True)

chart_def = """
{
  chart: {
    type: 'spline',
    inverted: false,
    backgroundColor: '#1e1e1e'
  },
  title: {
    text: 'Atmosphere Temperature by Altitude',
    style: { "color": "#FFFFFF" }
  },
  subtitle: {
    text: '',
    style: { "color": "#FFFFFF" }
  },
  xAxis: {
    reversed: false,
    title: {
      enabled: true,
      text: 'Date -> Year - Month',
      style: { "color": "#FFFFFF" }
    },
    labels: {
      style: { "color": "#FFFFFF" }
    },
    lineColor: '#FFFFFF',
    tickColor: '#FFFFFF',
    gridLineColor: '#444444',
    maxPadding: 0.05,
    showLastLabel: true
  },
  yAxis: {
    title: {
      text: 'Average Sales',
      style: { "color": "#FFFFFF" }
    },
    labels: {
      style: { "color": "#FFFFFF" }
    },
    lineColor: '#FFFFFF',
    gridLineColor: '#444444',
    lineWidth: 2
  },
  legend: {
    enabled: false
  },
  tooltip: {
    backgroundColor: '#333333',
    style: { "color": "#FFFFFF" },
    headerFormat: '<b>{series.name}</b><br/>',
    pointFormat: '{point.y}/-'
  },
  plotOptions: {
    spline: {
      marker: {
        enabled: false
      }
    }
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

    h1 = jp.QDiv(a=wp, text="Analysis of Market Sales", classes="text-h2 text-center text-white mt-6 mb-4")
    

    hc = jp.HighCharts(a=wp, options=chart_def)
    hc.options.title.text = "Average Sales by Month"
    hc.options.xAxis.categories = list(month_average.index)
    hc.options.series[0].data = list(month_average['Total_Sales'])

    return wp

jp.justpy(app)
