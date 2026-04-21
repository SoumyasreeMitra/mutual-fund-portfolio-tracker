Good — this is the part recruiters actually read.
We’ll make your README **clean, structured, and impressive without fluff**.

Copy this directly into your `README.md` 👇

---

# 📊 Mutual Fund Portfolio Tracker

An end-to-end **data engineering and analytics project** that tracks mutual fund investments, processes real NAV data, and provides interactive portfolio insights through a dashboard.

---

## 🚀 Overview

This project simulates a real-world data pipeline for financial analytics. It ingests mutual fund NAV data, processes it using Python, stores it in MySQL, and enables analysis through SQL and an interactive Streamlit dashboard.

The goal is to demonstrate how raw financial data can be transformed into meaningful insights using a scalable architecture.

---

## 🏗️ Architecture

```text
AMFI NAV Data → Python ETL → MySQL Database → SQL Analytics → Streamlit Dashboard
```

---

## ⚙️ Tech Stack

* **Python** – Core programming & ETL
* **Pandas / NumPy** – Data processing
* **MySQL** – Relational database
* **SQL** – Analytical queries
* **Streamlit** – Interactive dashboard
* **PySpark** – Scalable data processing (demo)

---

## 📌 Features

* 🔄 Automated ETL pipeline (data ingestion, cleaning, transformation)
* 🗄️ Structured storage using MySQL
* 📊 Advanced SQL analytics (joins, aggregations, window functions)
* 📈 Interactive dashboard with charts and KPIs
* 🔍 Portfolio filtering and real-time refresh simulation
* 📥 Export portfolio data to CSV
* ⚡ Spark integration for scalable processing (demonstration)

---

## 📊 Dashboard Highlights

* Total Investment, Current Value, Profit & Return %
* Fund-wise performance analysis
* Portfolio allocation (pie chart)
* Investment distribution (bar chart)
* Dynamic filtering and auto-refresh

---

## 🧠 Key Concepts Demonstrated

* ETL Pipeline Design
* Data Modeling (fact & dimension style tables)
* SQL Analytics & Window Functions
* Batch vs Real-Time Processing (conceptual)
* Scalable Processing using Spark

---

## 🗃️ Database Design

### Tables:

* **nav_data** → Stores mutual fund NAV history
* **portfolio** → Stores user investments

SQL queries are organized in:

```text
database/queries.sql
```

---

## ▶️ How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run ETL pipeline

```bash
python scripts/run_pipeline.py
```

### 3. Launch dashboard

```bash
streamlit run dashboard/app.py
```

---

## 📸 Screenshots

### 📊 Dashboard
![Dashboard](assets/dashboard.png)

### 📁 Portfolio Table
![Portfolio](assets/portfolio.png)

### 📈 Charts
![Charts](assets/barchart.png)
![Charts](assets/piechart.png)

### 🗄️ MySQL Database
![Database](assets/toprankingfunds.png)
![Database](assets/totalinvestment.png)
![Database](assets/totalprofit.png)
![Database](assets/currentvalue.png)
---

## 📈 Sample Insights

* Identify top-performing funds
* Analyze portfolio distribution
* Track investment growth over time
* Compare returns across funds

---

## 🚧 Future Enhancements

* Real-time data ingestion using streaming tools
* Cloud deployment (AWS / GCP)
* User authentication system
* Predictive analytics using ML models

---

## 💡 Project Highlights

* Built a complete **data pipeline + analytics system**
* Integrated backend processing with frontend visualization
* Designed for scalability and real-world use cases

---

## 👤 Author

**Soumyasree Mitra**

