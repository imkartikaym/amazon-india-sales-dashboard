# 🇮🇳 Amazon India Sales & Business Intelligence Dashboard

### End-to-End Data Analytics | Python | SQL | Streamlit | Business Intelligence

## 📌 Project Overview

The **Amazon India Sales & Business Intelligence Dashboard** is an end-to-end data analytics project designed to analyse sales performance, profitability, product performance, order status, payment methods, fulfilment channels, and geographic sales distribution.

The primary objective is to transform raw sales data into meaningful business insights through interactive visualisations and key performance indicators (KPIs).

This dashboard is designed for non-technical business stakeholders, enabling them to monitor business performance and make data-driven decisions through a simple and intuitive interface.

## 🎯 Business Objectives

The project focuses on answering four important business questions:

**1. Overall Sales & Profit Performance**
- What are the total sales and profits?
- How many orders and units have been sold?
- What is the Average Order Value (AOV)?
- How is monthly sales and profit performance changing?
- What is the overall profit margin?

**2. Category & Product Performance**
- Which product categories generate the highest sales?
- Which categories contribute the most profit?
- What are the top 10 products by sales?
- Which products drive business performance?

**3. Order Status & Revenue Loss**
- How many orders are delivered, shipped, returned, and cancelled?
- What is the overall return rate?
- What is the cancellation rate?
- Which categories experience more returns and cancellations?

**4. Payment, Fulfilment & Geographic Performance**
- Which payment methods generate the highest sales?
- How do fulfilment methods contribute to sales and profit?
- Which Indian states generate the highest revenue?
- How does geographic performance vary across states?

## 📊 Key Performance Indicators (KPIs)

| KPI | Description |
|---|---|
| Total Sales | Overall sales revenue |
| Total Profit | Overall business profit |
| Total Orders | Number of unique orders |
| Units Sold | Total quantity sold |
| Average Order Value | Sales divided by unique orders |
| Profit Margin | Profit as a percentage of sales |
| Return Rate | Returned orders as a percentage of orders |
| Cancellation Rate | Cancelled orders as a percentage of orders |

## 📁 Dataset Information

**Dataset:** Amazon Sales Data India

The dataset contains 10,000 records and 13 columns.

Key attributes include:
- Order ID
- Order Date
- Category
- Product
- Quantity
- Unit Price (INR)
- Discount Percentage
- Total Sales (INR)
- Profit (INR)
- Payment Method
- Fulfilment
- Order Status
- Shipping State

**Dataset period:** January 2024 – August 2026.

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| SQL | Business data analysis |
| Plotly | Interactive visualisations |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control and project management |

## 📈 Dashboard Modules

- Overall Sales & Profit Analysis
- Monthly Sales and Profit Trends
- Category-wise Performance
- Top 10 Products Analysis
- Order Status Distribution
- Returns and Cancellation Analysis
- Payment Method Analysis
- Fulfilment Performance
- State-wise Sales and Profit Analysis

## 📂 Project Structure

```text
amazon-india-sales-dashboard/
│
├── data/
│   ├── Amazon Sales Data India.xlsx
│   └── README.md
│
├── dashboard/
│   └── app.py
│
├── notebooks/
│   └── exploratory_data_analysis.ipynb
│
├── src/
│   ├── data_cleaning.py
│   └── analysis.py
│
├── sql/
│   └── business_queries.sql
│
├── visuals/
│   └── README.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation & Execution

**Step 1: Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/amazon-india-sales-dashboard.git
```

**Step 2: Navigate to the project directory**

```bash
cd amazon-india-sales-dashboard
```

**Step 3: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Run the Streamlit dashboard**

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your default web browser.

## 💡 Business Value

This project demonstrates how data analytics can support business decision-making by:

- Monitoring overall business performance.
- Identifying profitable products and categories.
- Understanding customer order outcomes.
- Evaluating payment and fulfilment channels.
- Identifying high-performing geographic markets.
- Highlighting potential areas for operational improvement.

## 🚀 Future Enhancements

- Deploy the dashboard using Streamlit Community Cloud.
- Add advanced SQL-based analytics.
- Introduce year-over-year and month-over-month comparisons.
- Develop interactive geographic visualisations.
- Add automated data-quality checks.
- Implement downloadable business reports.

## 👨‍💻 Author

**Kartikay Mathur**

Data Analytics | Business Intelligence | Python | SQL | AI & Machine Learning

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.

**Project:** Amazon India Sales & Business Intelligence Dashboard  
**Category:** Data Analytics & Business Intelligence  
**Status:** Development Completed | Deployment Pending
