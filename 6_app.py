import justpy as jp
import pandas as pd

data = pd.read_csv("reliance_mart_sales.csv", parse_dates=['Date'])
data['Month'] = data['Date'].dt.strftime('%Y-%m')
month_average = data.groupby(['Month', 'Product_Category'])['Total_Sales'].mean(numeric_only=True).unstack()

chart_def = """{
  chart: {
    type: 'areaspline',
    backgroundColor: '#1e1e1e',
    spacing: [10, 10, 15, 10]
  },
  title: {
    text: 'Average Sales by Product Category (Monthly)',
    style: { "color": "#FFFFFF" }
  },
  subtitle: {
    text: null
  },
  xAxis: {
    categories: [],
    tickmarkPlacement: 'on',
    tickWidth: 1,
    lineWidth: 1,
    labels: { style: { "color": "#FFFFFF" }, rotation: -45 }
  },
  yAxis: {
    title: {
      text: 'Average Sales ',
      style: { "color": "#FFFFFF" }
    },
    labels: { style: { "color": "#FFFFFF" } },
    gridLineColor: '#444444',
    min: 0
  },
  legend: {
    layout: 'horizontal',
    align: 'center',
    verticalAlign: 'bottom',
    borderWidth: 0,
    itemStyle: { "color": "#FFFFFF" },
    itemHoverStyle: { "color": "#00E676" },
    itemHiddenStyle: { "color": "#888888" }
  },
  tooltip: {
    shared: true,
    backgroundColor: '#333333',
    style: { "color": "#FFFFFF" },
    valuePrefix: '₹',
    valueDecimals: 0
  },
  credits: { enabled: false },
  plotOptions: {
    series: { pointPlacement: 'on' },
    areaspline: {
      fillOpacity: 0.5,
      marker: { enabled: true, radius: 2 }
    }
  },
  series: []
}"""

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

    jp.QDiv(a=wp, text="Analysis of Market Sales", classes="text-h2 text-center text-white mt-6 mb-4")
    

    hc = jp.HighCharts(a=wp, options=chart_def)

    # Set months as categories
    hc.options.xAxis.categories = list(month_average.index)

    # Convert DataFrame into HighCharts series format
    hc_data = [{"name": col, "data": list(month_average[col].fillna(0))} 
               for col in month_average.columns]

    hc.options.series = hc_data

    return wp

jp.justpy(app)
