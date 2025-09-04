# 📊 Market Sales Data Visualization (JustPy + HighCharts)

This project visualizes **Reliance Mart sales data** using Python, Pandas, and [JustPy](https://justpy.io/).  
Multiple apps (`1_app.py` – `7_app.py`) show different types of charts like spline, pie, and line charts, styled with **dark mode** for a modern dashboard look.

---

## 🚀 Features
- Interactive charts built with **HighCharts**.
- **Dark mode UI** for better visualization.
- Uses **Pandas** to preprocess sales data (`reliance_mart_sales.csv`).
- Multiple apps for different chart types.

---

## 📂 Project Structure

```
project_3/
│-- 1_app.py          # Basic JustPy setup
│-- 2_app.py          # Sales analysis chart
│-- 3_app.py
│-- 4_app.py
│-- 5_app.py
│-- 6_app.py
│-- 7_app.py          # Final app with dark mode
│-- data_any.py       # Helper / additional code
│-- reliance_mart_sales.csv   # Dataset
│-- docs.txt          # Documentation / notes
│-- README.md         # Project description (this file)
```

---

## ⚙️ Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/market-sales-visualization.git
   cd market-sales-visualization
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # Mac/Linux
   venv\Scripts\activate      # Windows
   ```

3. Install dependencies:
   ```bash
   pip install justpy pandas matplotlib pytz
   ```

---

## ▶️ Running the App

Run any of the Python app files. For example:

```bash
python 7_app.py
```

Then open your browser at **http://127.0.0.1:8000** to see the dashboard.

---

## 📊 Dataset

- File: `reliance_mart_sales.csv`
- Contains columns like:
  - `Date`
  - `Product_Category`
  - `Total_Sales`

The apps group, aggregate, and visualize this data interactively.

---

## 🌙 Dark Mode

The UI uses:
- Dark background (`#1e1e1e` / `#000000`)
- White text (`#FFFFFF`)
- Bright green line (`#00E676`) for charts

---

## 🤝 Contributing

Feel free to fork this repo and submit PRs with improvements or new visualizations.

---

## 📜 License

This project is licensed under the MIT License.
