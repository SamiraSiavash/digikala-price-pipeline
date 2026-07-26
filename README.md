# 📱 Digikala Mobile Price Pipeline

A **daily ETL pipeline** that collects **mobile phone prices** from the Digikala API, stores the data in **PostgreSQL**, and is orchestrated using **Apache Airflow**.

The project demonstrates a complete **Data Engineering workflow** including data extraction, transformation, loading, scheduling, and historical data collection.

---

## 🚀 Project Overview

Every day, the pipeline performs the following steps:

1. **Extract** mobile phone information from the Digikala API
2. **Transform** the JSON response into a structured dataset
3. **Load** the data into PostgreSQL
4. **Schedule** the ETL process automatically using Apache Airflow

Unlike many simple ETL examples, this project **preserves historical data** by appending new records on every execution instead of replacing previous data.

The collected historical data is visualized through interactive Grafana dashboards, enabling daily monitoring of price trends, brand comparisons, and market analysis.

---

## 🏗️ Architecture

```
                Digikala API
                      │
                      ▼
              Python ETL Pipeline
                      │
                      ▼
              Apache Airflow DAG
                      │
                      ▼
                 PostgreSQL
                      │
                      ▼
               Grafana Dashboard
```

---

## ⚙️ Technologies

- **Python**
- **Apache Airflow**
- **PostgreSQL**
- **Pandas**
- **Grafana**
- **Docker**
- **Requests**
- **JSON Normalization**
- **Logging**

---

## 📂 Project Structure

```
digikala-price-pipeline/
│
├── dags/
│   └── digikala_pipeline.py
│
├── src/
│   ├── __init__.py
│   └── digikala_etl.py
│
├── screenshots/
│   ├── 01_architecture_diagram.png
│   ├── 02_airflow_dag_list.png
│   ├── 03_airflow_graph_view.png
│   ├── 04_airflow_task_logs.png
│   ├── 05_postgres_mobiles_table.png
│   ├── 06_grafana_dashboard_overview.png
│   └── 07_price_trend.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔄 ETL Workflow

### **Extract**

- Connect to the Digikala public API
- Retrieve multiple pages of mobile phone products
- Handle HTTP requests and API responses

### **Transform**

- Normalize nested JSON
- Select required attributes
- Rename columns
- Prepare clean tabular data

### **Load**

- Create the PostgreSQL table (if it does not exist)
- Insert new records
- Store the **execution timestamp** for each row

---

## 📊 Stored Information

Each execution stores:

- Product ID
- Persian Title
- English Title
- Product URL
- Brand
- Categories
- Rating
- Selling Price
- Recommended Retail Price (RRP)
- **Scraped Timestamp**

---

## ⏰ Scheduling

The ETL pipeline is scheduled using **Apache Airflow**.

**Schedule:**

```text
@daily
```

Airflow is responsible for:

- Triggering the ETL pipeline
- Monitoring execution
- Managing retries
- Logging execution history

---

## 📊 Grafana Dashboard

The project includes an interactive Grafana dashboard built on top of PostgreSQL.

Available visualizations include:

- Daily average price trend
- Average price by brand
- Price distribution
- Highest-priced products
- Product count by brand
- Historical price monitoring

---

## 📸 Screenshots
### Overview

![Overview](screenshots/06_grafana_dashboard_overview.png)

---

### Price Trends

![Price Trends](screenshots/07_price_trend.png)

---

### Airflow DAG

![Airflow DAG](screenshots/02_airflow_dag_list.png)

---

### DAG Graph View

![Graph View](screenshots/03_airflow_graph_view.png)

---

### Task Logs

![Task Logs](screenshots/04_airflow_task_logs.png)

---

### PostgreSQL Data

![PostgreSQL](screenshots/05_postgres_mobiles_table.png)

---

## 📈 Future Improvements

- Planned enhancements include:
- ClickHouse Integration
- Kafka Streaming
- Docker Compose Deployment
- GitHub Actions CI/CD
- Price Alerts
- Data Quality Checks
- Anomaly Detection

---

## ▶️ Running the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the ETL manually:

```bash
python src/digikala_etl.py
```

Or trigger it using Airflow:

```text
digikala_pipeline
```

---

## 💡 Learning Objectives

This project demonstrates practical experience with:

- **ETL Pipeline Development**
- **REST API Integration**
- **Data Transformation**
- **PostgreSQL**
- **Apache Airflow**
- **Python Logging**
- **Workflow Automation**
- **Grafana Dashboard Development**

---

## 👩‍💻 Author

**Samira Siavash**

🔗 GitHub: [https://github.com/SamiraSiavash](https://github.com/SamiraSiavash)

🔗 LinkedIn: [https://linkedin.com/in/samira-siavash](https://linkedin.com/in/samira-siavash)

---

## ⭐ If you found this project useful, consider giving it a Star.
