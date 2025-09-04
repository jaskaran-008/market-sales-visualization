import justpy as jp
import pandas as pd

data = pd.read_csv("reliance_mart_sales.csv", parse_dates=['Date'])
data['Month'] = data['Date'].dt.strftime('%Y-%m')
month_average = data.groupby(['Month', 'Product_Category'])['Total_Sales'].mean(numeric_only=True).unstack()

chart_def = """
{
  chart: {
    type: 'areaspline'
  },
  title: {
    text: 'Average Sales by Product Categories'
  },
  legend: {
    layout: 'vertical',
    align: 'left',
    verticalAlign: 'top',
    x: 120,
    y: 70,
    floating: false,
    borderWidth: 1,
    backgroundColor: 'var(--highcharts-background-color, #ffffff)'
  },
  xAxis: {
    categories: [],
    startOnTick: true,
    endOnTick: true,
    tickmarkPlacement: 'on'
  },
  yAxis: {
    title: {
      text: 'Average Sales'
    }
  },
  tooltip: {
    shared: true
  },
  credits: {
    enabled: false
  },
  plotOptions: {
    series: {
      pointPlacement: 'on'
    },
    areaspline: {
      fillOpacity: 0.5
    }
  },
  series: []
}
"""

def app():
    wp = jp.QuasarPage()
    jp.QDiv(a=wp, text="Analysis of Market Sales", classes="text-h2 text-center")
    jp.QDiv(a=wp, text="These Graphs represent Market Sales")

    hc = jp.HighCharts(a=wp, options=chart_def)

    # Set months as categories
    hc.options.xAxis.categories = list(month_average.index)

    # Convert DataFrame into HighCharts series format
    hc_data = [{"name": col, "data": list(month_average[col].fillna(0))} 
               for col in month_average.columns]

    hc.options.series = hc_data

    return wp

jp.justpy(app)
