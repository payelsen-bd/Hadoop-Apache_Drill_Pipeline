📌 Title

Scalable Hadoop–Apache Drill Pipeline for IoT-Based Energy Data Analytics

📖 Overview

This project presents an end-to-end big data analytics pipeline built using the Hadoop ecosystem and Apache Drill for SQL-based querying. The system is designed to process and analyze large-scale IoT smart meter data in a distributed environment.

A synthetic dataset of 10 million records is utilized to simulate real-world energy consumption scenarios, enabling efficient storage, distributed processing, and scalable analytics.

🎯 Objective

The primary goal of this project is to:

Develop a scalable data pipeline for large IoT datasets Enable distributed storage and processing using Hadoop Perform interactive SQL analytics using Apache Drill
Demonstrate real-world big data system integration

🧩 System Architecture

The pipeline follows a structured workflow:

Data Generation → HDFS Storage → YARN Resource Management → Apache Drill SQL Queries → Analytical Results

⚙️ Technologies Used
Virtualization: Oracle VM VirtualBox
Operating System: Ubuntu Linux
Big Data Framework: Apache Hadoop (HDFS, YARN)
SQL Engine: Apache Drill
Scripting: Python (for MapReduce simulation)

📊 Dataset
Size: 10 million records
Type: Synthetic IoT smart meter data
Features include:
Energy consumption (kWh)
Voltage, current, power factor
Temperature, humidity, rainfall
Time-based features (hour, day_of_week)

A smaller sample dataset is included in the repository for demonstration purposes.

🔍 Key Functionalities
✔ Distributed storage using HDFS
✔ Resource management via YARN
✔ SQL-based querying without schema (Apache Drill)
✔ Aggregation and analytical queries (hourly, daily, location-based)
✔ Hadoop MapReduce-style data processing
📈 Sample Analytics

The system supports queries such as:

Hourly average energy consumption
Location-wise energy usage
Peak demand hour detection
Environmental impact analysis
🚀 Key Contributions
✅ End-to-end Hadoop-based big data pipeline
✅ Integration of distributed storage and SQL analytics
✅ Scalable processing of large IoT datasets
✅ Practical implementation using VirtualBox environment
✅ Reproducible setup for research and learning


📁 Output
Hadoop MapReduce aggregated results
SQL query outputs via Apache Drill
Structured CSV outputs for further analysis

🔮 Future Work
Integration with real-time streaming (Apache Kafka)
Use of distributed ML frameworks (Spark MLlib)
Deployment on cloud platforms (AWS / Azure)
Advanced analytics and visualization dashboards

🧾 Summary (Short Version for Top)

👉
This project demonstrates a scalable Hadoop and Apache Drill-based pipeline for distributed storage and SQL analytics on large-scale IoT energy datasets.
