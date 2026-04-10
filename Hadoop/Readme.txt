Hadoop + Apache Drill Setup using VirtualBox
===========================================

Overview:
---------
This project demonstrates a complete big data environment setup using 
VirtualBox with Ubuntu, Hadoop (HDFS + YARN), and Apache Drill for SQL-based querying.

The system enables distributed storage and SQL analytics on large-scale datasets.

Environment Setup:
------------------
Virtualization:
- Oracle VM VirtualBox

Operating System:
- Ubuntu 24.04 LTS

Big Data Framework:
- Apache Hadoop (HDFS, YARN)

SQL Engine:
- Apache Drill

System Requirements:
--------------------
- Minimum RAM: 4 GB (Recommended: 8 GB)
- Storage: 20 GB+
- Java: JDK 8 or 11

Installation Steps:
-------------------

1. VirtualBox Setup:
   - Install VirtualBox
   - Create new VM
     Name: Hadoop-VM
     RAM: 4096 MB
     Storage: 20 GB
   - Install Ubuntu OS

2. Install Java:
   sudo apt update
   sudo apt install openjdk-8-jdk

3. Install Hadoop:
   - Download Hadoop
   - Extract:
     tar -xvzf hadoop-3.x.x.tar.gz
   - Configure environment variables:
     export HADOOP_HOME=~/hadoop
     export PATH=$PATH:$HADOOP_HOME/bin

4. Configure HDFS:
   - Edit core-site.xml and hdfs-site.xml
   - Format namenode:
     hdfs namenode -format

5. Start Hadoop:
   start-dfs.sh
   start-yarn.sh

6. Install Apache Drill:
   - Download Drill
   - Extract:
     tar -xvzf apache-drill-x.x.x.tar.gz
   - Start Drill:
     ./bin/drill-embedded

7. Configure HDFS in Drill:
   - Open Drill Web UI:
     http://localhost:8047

   - Enable DFS storage plugin:
     http://localhost:8047/storage/dfs/update

   - Example config:
     {
       "type": "file",
       "enabled": true,
       "connection": "hdfs://localhost:9000/",
       "workspaces": {
         "root": {
           "location": "/",
           "writable": false
         }
       },
       "formats": {
         "csv": {
           "type": "text",
           "extensions": ["csv"],
           "delimiter": ","
         }
       }
     }

Usage:
------

Upload Data to HDFS:
hdfs dfs -put smartmeter_10m.csv /

Run SQL Queries in Drill:

SELECT COUNT(*) 
FROM dfs.`smartmeter_10m.csv`;

SELECT hour, AVG(energy_consumption_kWh)
FROM dfs.`smartmeter_10m.csv`
GROUP BY hour
ORDER BY hour;

SELECT location, SUM(energy_consumption_kWh)
FROM dfs.`smartmeter_10m.csv`
GROUP BY location;

Output:
-------
- Distributed data stored in HDFS
- SQL query results via Apache Drill

Notes:
------
- Full dataset not included due to size limitations
- Sample dataset can be used for testing
- Designed for scalable big data analytics

Author:
-------
Payel Sen
MSc CSE Researcher (CUET)