# 📊 Sales Performance Analytics Dashboard

An interactive, web-based sales analytics dashboard built with **Python**, **Streamlit**, and **Plotly**. Explore sales trends, regional performance, product profitability, and discount impact through interactive filters and visualizations.

![Dashboard Preview](asset/dashboard/preview.png)

---

## 🎯 Problem Statement

Sales teams often spend hours manually compiling reports in Excel to answer questions like:
- *"Which region is underperforming this quarter?"*
- *"How do discounts affect our profit margins?"*
- *"What are our top-selling product categories?"*

This dashboard provides an interactive, self-service analytics tool that updates its visualizations as filters are applied.

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Dynamic Filters** | Filter by date range, region, category, and customer segment |
| **KPI Cards** | Total Sales, Total Profit, Profit Margin, Avg Order Value, Avg Discount |
| **Sales Trend** | Monthly revenue trajectory |
| **Profit Trend** | Monthly profit tracking |
| **Category Breakdown** | Horizontal bar chart ranking product categories |
| **Regional Distribution** | Donut chart showing sales share by region |
| **Sales vs Profit Scatter** | Identify outliers with discount color-coding and quantity sizing |
| **Discount Impact** | Explore how discount ranges relate to profit margins |
| **Segment Performance** | Sales and profit comparison across customer segments |
| **Top/Bottom Performers** | Best and worst sub-categories by profit |
| **Raw Data Explorer** | Sortable, downloadable data table |

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Language** | Python 3.10+ |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Plotly |
| **App Framework** | Streamlit |
| **Deployment option** | Streamlit Community Cloud |
| **Version Control** | Git + GitHub |

## 📁 Project Structure

```text
sales-dashboard/
├── app.py
├── data/
│   └── SampleSuperstore.csv
├── utils/
│   ├── __init__.py
│   ├── data_loader.py
│   └── charts.py
├── asset/
│   └── dashboard/
│       └── preview.png
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Chenthurr/sales-dashboard.git
   cd sales-dashboard
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   **Windows PowerShell**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

   Open the local URL printed by Streamlit (typically `http://localhost:8501`).

## 🌐 Deployment

The app can be deployed to **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Sign in to Streamlit Community Cloud and connect the repository.
3. Select `app.py` as the application entry point.
4. Deploy and verify the app.

Deployment is an available setup path; this README does not claim that a live hosted instance is currently running.

## 📊 Analysis Use Cases

Use the dashboard to explore:
- Revenue and profit trends over time
- Regional and category performance
- Discount levels and their relationship to profitability
- Customer segment performance
- Top and bottom sub-categories

## 🧪 Future Enhancements

- [ ] Connect to SQLite/PostgreSQL instead of reading a CSV file.
- [ ] Add authentication if the app is deployed for multiple users.
- [ ] Export filtered reports as PDF or Excel.
- [ ] Add sales forecasting and clearly evaluate forecast error.
- [ ] Add scenario analysis for discount strategies.
- [ ] Dockerize the application for reproducible deployment.

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

## 🙋 About the Author

**Chenthurr C K** — B.Tech Artificial Intelligence & Data Science student interested in AI, data analytics, and software engineering.

- [LinkedIn](https://www.linkedin.com/in/chenthurr-c-k-901ab0289/)
- Email: pchenthurr@gmail.com
- [Portfolio](https://chenthurrck-portfolio.netlify.app)

---

> Built with Python, Pandas, Plotly, and Streamlit.
