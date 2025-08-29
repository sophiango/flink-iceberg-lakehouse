# Flink + Kafka + Iceberg Lakehouse Demo

This project is a **real-time streaming pipeline** that ingests simulated **music/TV click events** into Kafka, processes them with Flink, and stores/query them with Iceberg + Trino.

## 🚀 Components
- **Kafka** – event broker for clickstream data
- **Flink** – real-time processing engine
- **MinIO** – S3-compatible object store for Iceberg tables
- **Apache Iceberg** – data lakehouse table format
- **Trino** – SQL query engine

## 🔧 Setup
1. Start services:
```bash
   docker-compose up -d
```
2. Generate fake events:
```bash
python3 scripts/click_generator.py
```
3. Build & run flink job:
```bash
cd jobs/music-clicks
mvn clean package
docker cp target/music-clicks-job-1.0-SNAPSHOT.jar jobmanager:/opt/flink/usrlib/
docker exec -it jobmanager ./bin/flink run /opt/flink/usrlib/music-clicks-job-1.0-SNAPSHOT.jar
```
4. Verify Flink UI

http://localhost:8081