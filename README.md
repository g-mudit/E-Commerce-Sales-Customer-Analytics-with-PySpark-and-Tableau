# 🛠️ Sales Data Pipeline & Visualization Project  

## 📌 Project Overview  
This project demonstrates an **end-to-end data pipeline** built with **PySpark** for ETL and **Tableau** for visualization.  

- **Source Data**: Online Retail transactions dataset (`OnlineRetail.csv`)  
- **Pipeline**: Raw → Bronze → Silver → Gold → Export  
- **Output**: `sales_gold.csv` (cleaned, aggregated dataset ready for BI tools)  
- **Visualization**: Interactive dashboards in Tableau  

The project highlights **data engineering, transformation, and business intelligence skills**.  

---

## ⚙️ Tech Stack  
- **Language**: Python (PySpark, Pandas)  
- **Data Processing**: Apache Spark  
- **Storage**: Local file system (CSV / Parquet)  
- **Visualization**: Tableau Public (free version)  

---

## 📂 Project Structure  
```bash
project_sc/
│── src/
│   ├── pipeline.py        # Main entry point (runs ETL pipeline)
│   ├── ingestion.py       # Load raw → bronze
│   ├── transformation.py  # Bronze → silver → gold
│── data/
│   ├── raw/               # Source dataset (OnlineRetail.csv)
│   ├── bronze/            # Cleaned data
│   ├── silver/            # Transformed intermediate data
│   ├── gold/              # Final aggregated dataset
│── export/
│   ├── sales_gold.csv     # Final dataset for Tableau
│── dashboards/
│   ├── tableau_dashboard.twbx # Tableau packaged workbook
│── README.md              # Project documentation
```

# ETL Pipeline

## Raw → Bronze

- **Load dataset into Spark DataFrame**
- **Handle missing values**
- **Basic type casting**

## Bronze → Silver

- **Feature engineering**: 
  - Calculate `revenue = Quantity × Price`
- **Date parsing**: 
  - Convert `InvoiceDate` to `Invoice Day`
- **Remove duplicates & invalid records**

## Silver → Gold

- **Aggregations**:
  - Total Quantity per country
  - Total Revenue per country
  - Unique Customers per country

- **Export**:
  - Save as `sales_gold.csv` for BI tools

## 📊 Dashboards in Tableau

Dashboards created in **Tableau Public** using `sales_gold.csv`:

- **Sales by Country**: Total revenue and quantity breakdown per region
- **Top Customers**: Ranking by revenue contribution
- **Product Performance**: Best-selling items
- **Time Analysis**: Sales trends by invoice day

## 🚀 How to Run

1. **Clone the repo**

```bash
git clone https://github.com/your-username/project_sc.git
cd project_sc
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

3. **Run the pipeline**

```bash
python src/pipeline.py
```

4. **Open  `sales_gold.csv` in Tableau Public to explore dashboards**

## 📈 Results

- Cleaned and structured sales dataset
- Automated ETL pipeline with PySpark
- Interactive Tableau dashboards for insights

