import justpy as jp
import pandas as pd

# Load data
data = pd.read_csv("reliance_mart_sales.csv", parse_dates=['Date'])
data['Month'] = data['Date'].dt.strftime('%Y-%m')

# Sum sales per category across all months
category_totals = data.groupby('Product_Category')['Total_Sales'].sum()

# Convert to HighCharts pie data format
pie_data = [{"name": cat, "y": val} for cat, val in category_totals.items()]

# Highcharts config for pie chart (dark mode + legend + attractive colors)
chart_def = f"""
{{
  chart: {{
    type: 'pie',
    backgroundColor: '#1e1e1e'
  }},
  title: {{
    text: 'Market Sales Share by Category',
    style: {{ "color": "#FFFFFF" }}
  }},
  tooltip: {{
    backgroundColor: '#333333',
    style: {{ "color": "#FFFFFF" }},
    pointFormat: '<b>{{point.percentage:.1f}}%</b>'
  }},
  legend: {{
    enabled: true,
    align: 'center',
    verticalAlign: 'bottom',
    itemStyle: {{ "color": "#FFFFFF" }},
    itemHoverStyle: {{ "color": "#00E676" }},
    itemHiddenStyle: {{ "color": "#888888" }}
  }},
  plotOptions: {{
    pie: {{
      allowPointSelect: true,
      cursor: 'pointer',
      showInLegend: true,
      colors: ['#00E676', '#FF6D00', '#2979FF', '#F50057', '#FFD600', '#AA00FF', '#00BFA5'],
      dataLabels: {{
        enabled: true,
        format: '{{point.name}}: {{point.percentage:.1f}} %',
        style: {{ "color": "#FFFFFF", "textOutline": "none" }}
      }}
    }}
  }},
  series: [{{
    name: 'Sales Share',
    colorByPoint: true,
    data: {pie_data}
  }}]
}}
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

    jp.QDiv(a=wp, text="Analysis of Market Sales", classes="text-h2 text-center text-white mt-6 mb-4")
    jp.QDiv(a=wp, 
            classes="text-center text-white mb-6")

    hc = jp.HighCharts(a=wp, options=chart_def)
    return wp

jp.justpy(app)
