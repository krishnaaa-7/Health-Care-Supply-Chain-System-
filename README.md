# 🏥 Healthcare Supply Chain Analytics Data Pipeline

## 📌 Overview
This project implements a **production-style ETL data pipeline** for healthcare supply chain analytics.  
It extracts raw supply chain data, applies transformations and validations, and loads the processed data into a database-ready structure.

The pipeline is **fully containerized using Docker** and runs consistently across environments without requiring cloud access.

This project was built as part of the **Healthcare Supply Chain Analytics Data Pipeline Challenge** for a **Data Engineering Intern** role.

---

## 🎯 Problem Statement
Healthcare supply chains generate data from multiple sources such as orders, suppliers, and inventory systems.  
The challenge is to design a **robust, scalable, and reliable data pipeline** that:

- Handles raw data ingestion
- Performs data validation and transformations
- Loads clean data into a structured format
- Is production-ready and deployable

---

## 🧱 Architecture

            ┌──────────────┐
            │   CSV Data   │
            │ (Raw Input)  │
            └──────┬───────┘
                   │
            ┌──────▼───────┐
            │   Extract    │
            │  (Pandas)    │
            └──────┬───────┘
                   │
            ┌──────▼───────┐
            │  Transform   │
            │ - Clean data │
            │ - Compute    │
            │   total_cost │
            └──────┬───────┘
                   │
            ┌──────▼───────┐
            │    Load      │
            │ (SQLAlchemy) │
            └──────┬───────┘
                   │
            ┌──────▼───────┐
            │ Target Table │
            │ (Database)   │
            └──────────────┘


---

## 📁 Project Structure

healthcare-supply-chain-pipeline/
├── data/
│ └── sample_data.csv
├── src/
│ ├── init.py
│ ├── etl.py
│ ├── pipeline.py
│ ├── database.py
│ └── config.py
├── docker/
│ └── Dockerfile
├── tests/
├── requirements.txt
├── README.md
└── venv/


---

## 🔄 ETL Pipeline Details

### 1️⃣ Extract
- Reads raw CSV healthcare supply chain data
- Uses `pandas.read_csv`
- Handles file path resolution inside Docker

### 2️⃣ Transform
- Converts column names to lowercase
- Removes missing values
- Computes a new column:

total_cost = quantity × price


### 3️⃣ Load
- Uses SQLAlchemy to load transformed data
- Designed to be database-agnostic
- Ready for PostgreSQL / MySQL / SQLite

---

## 🗄️ Database Design

### Table: `supply_chain_orders`

| Column Name  | Data Type |
|-------------|----------|
| product_id  | Integer  |
| supplier    | String   |
| quantity    | Integer  |
| price       | Float    |
| total_cost  | Float    |

**Design Considerations**
- Cleaned data only
- Computed metrics stored
- Optimized for analytical queries

---

## 🐳 Docker Setup

### Build Docker Image
```bash
docker build -t healthcare-pipeline -f docker/Dockerfile .

##Run the pipline 

docker run --rm healthcare-pipeline


#Successful Output

INFO:root:Starting Healthcare Supply Chain Pipeline
INFO:root:Pipeline completed successfully


# Activate virtual environment
venv\Scripts\activate        # Windows
source venv/bin/activate    # Linux / Mac

# Install dependencies
pip install -r requirements.txt

# Run pipeline
python src/pipeline.py



-- Technologies Used

Python 3.11

Pandas

SQLAlchemy

Docker

Virtual Environments

Logging



🧪 Data Quality Checks

Null value removal

Column normalization

Data type consistency

Derived metric validation





🚀 Deployment Strategy

Although AWS access was not available, the pipeline is:

Fully containerized

Cloud-ready

Portable to AWS EC2 / ECS / EKS

Easily extendable to S3, RDS, Redshift



📊 Monitoring & Logging

Logging enabled for pipeline start and completion

Error tracebacks exposed for debugging

Docker logs used for monitoring execution



🧠 Design Decisions

Docker over direct AWS: ensures reproducibility

Pandas for ETL: suitable for batch healthcare datasets

Modular codebase: easy extension to Airflow or Prefect

Config abstraction: supports environment-based changes



🧩 Challenges Faced & Solutions
Challenge	Solution
Docker build failures	Resolved Linux dependency issues
File path errors	Used container-aware paths
Dependency conflicts	Created Docker-specific requirements
AWS access limitation	Implemented local production-ready pipeline


📈 Future Enhancements

Apache Airflow orchestration

Streaming with Kafka

PostgreSQL integration

Data validation with Great Expectations

CI/CD pipeline

Cloud deployment on AWS



🎥 Demo (Suggested)

Show Docker build

Show Docker run

Show logs

Explain ETL flow

👤 Author

Sreeram Venkata Phani Kiranmai 
Aspiring Data Engineer
Python | SQL | Docker | Data Pipelines



✅ Submission Checklist

✔ Complete ETL pipeline

✔ Dockerized deployment

✔ Clean project structure

✔ Documentation

✔ Production-ready design

