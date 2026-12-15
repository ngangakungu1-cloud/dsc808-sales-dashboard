# DSC 808 Sales Performance Dashboard

Dashboard URL: https://dsc808-sales-dashboard-8wwhmjkiqugcxtvdbprmfw.streamlit.app/

Repository URL: https://github.com/ngangakungu1-cloud/dsc808-sales-dashboard/tree/main

## Project Overview

Built an interactive Streamlit dashboard using Pandas and Plotly to explore sales revenue and units sold by region and product category.

All revenue values are displayed in Kenyan Shillings (KES).

## Key Features

- Sidebar multi-select filters for dynamic filtering by region and product category
- KPI metric cards for total revenue, average revenue, and total units sold
- Interactive Plotly bar chart showing total revenue by product category
- Interactive Plotly pie chart showing revenue share by region
- Expandable table showing the filtered sales data
- Revenue values formatted in KES

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly Express

## How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
