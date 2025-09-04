import justpy as jp
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from pytz import utc


data = pd.read_csv("reliance_mart_sales.csv", parse_dates=['Date'])
data['Week'] = data['Date'].dt.strftime('%Y-%W')
week_average = data.groupby(['Week']).mean(numeric_only=True)

chart_def = """
 {
  chart: {
    type: 'spline',
    inverted: false
  },
  title: {
    text: 'Atmosphere Temperature by Altitude'
  },
  subtitle: {
    text: ''
  },
  xAxis: {
    reversed: false,
    title: {
      enabled: true,
      text: 'Date -> Year - Week'
    },
    labels: {
      format: '{value}'
    },
    accessibility: {
      rangeDescription: 'Range: 1 to 80 km.'
    },
    maxPadding: 0.05,
    showLastLabel: true
  },
  yAxis: {
    title: {
      text: 'Average Sales'
    },
    labels: {
      format: '{value}'
    },
    accessibility: {
      rangeDescription: 'Range: -90°C to 20°C.'
    },
    lineWidth: 2
  },
  legend: {
    enabled: false
  },
  tooltip: {
    headerFormat: '<b>{series.name}</b><br/>',
    pointFormat: ' {point.y}/-'
  },
  plotOptions: {
    spline: {
      marker: {
        enable: false
      }
    }
  },
  series: [{
    name: 'Average Sales',
    data: [
      [1, 15], [10, -50], [20, -56.5], [30, -46.5], [40, -22.1],
      [50, -2.5], [60, -27.7], [70, -55.7], [80, -76.5]
    ]

  }]
}
"""


def app():

   wp = jp.QuasarPage()
   h1 = jp.QDiv(a = wp, text = "Analysis of Market Sales", classes = "text-h2 text-center ")
   p1 = jp.QDiv(a = wp, text = "These Graphs represent Market Sales")
   hc = jp.HighCharts(a = wp, options = chart_def)
   hc.options.title.text = "Average Sales by Week"
   hc.options.xAxis.categories = list(week_average.index)
   hc.options.series[0].data = list(week_average['Total_Sales'])
   return wp

jp.justpy(app)