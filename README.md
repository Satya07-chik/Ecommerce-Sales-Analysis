# E-commerce Sales Analysis Project

## Overview
Portfolio starter project to analyze e-commerce orders, sales, customers, products, categories, regions, discounts, and order outcomes.

**Data note:** `data/ecommerce_orders_sample.csv` contains 1,000 rows of fictional, generated demo data. Replace it with your own downloaded dataset before reporting real findings. No real customer or company data is included.

## Tools
Python (Pandas, Matplotlib), SQL (MySQL-compatible), Excel, and Power BI.

## Structure
- `data/ecommerce_orders_sample.csv` — sample order data
- `sql/ecommerce_analysis.sql` — SQL analysis queries
- `analysis.py` — Python analysis and chart generation
- `requirements.txt` — Python dependencies
- `notebooks/` — place Jupyter notebooks here
- `output/` — generated charts and KPI summary

## Run
```bash
pip install -r requirements.txt
python analysis.py
```
Charts and `kpi_summary.csv` are saved in `output/`.

## Business questions
1. What are total sales, delivered orders, and average order value?
2. Which products and categories generate the most revenue?
3. Which regions contribute most to sales?
4. How do sales trend month by month?
5. Which payment methods are most used?
6. What are cancellation and return rates?
7. How much discount is applied across orders?

## Power BI / Excel dashboard
Suggested KPI cards: Gross Sales, Net Sales, Total Orders, Delivered Orders, Average Order Value, Return Rate.
Suggested visuals: Monthly Net Sales, Sales by Category, Top Products, Sales by Region, Payment Method Mix, Order Status Mix.

## Resume description
**E-commerce Sales Analysis:** Analyzed order-level sales data using Python, SQL, Excel, and Power BI to explore revenue trends, product/category performance, regional sales, payment preferences, and order status. Only claim tools and dashboard work you have actually completed.
