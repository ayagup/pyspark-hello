# PySpark Docker Compose — Server / Client Setup

## Architecture

```
┌─────────────────────────────────────────────────────┐
│  spark-master  (port 7077 / Web UI 8080)            │
│                                                     │
│  spark-worker-1 (Web UI 8081)                       │
│  spark-worker-2 (Web UI 8082)                       │
│                                                     │
│  spark-client   → submits jobs to the master        │
└─────────────────────────────────────────────────────┘
```

All containers share:
- `./data`  → `/opt/spark/data`  (input/output files)
- `./jobs`  → `/opt/spark/jobs`  (PySpark job scripts)

---

## Quick Start

### 1. Build and start everything

```bash
docker compose up --build -d
```

### 2. Check the Web UIs

| UI | URL |
|----|-----|
| Spark Master | http://localhost:8080 |
| Worker 1 | http://localhost:8081 |
| Worker 2 | http://localhost:8082 |

### 3. Submit a job from the client container

```bash
# Open a shell on the client
docker exec -it spark-client bash

# Pi estimation
spark-submit --master spark://spark-master:7077 /opt/spark/jobs/pi_estimation.py 2000000

# Word count
spark-submit --master spark://spark-master:7077 /opt/spark/jobs/word_count.py

# DataFrame + SQL demo
spark-submit --master spark://spark-master:7077 /opt/spark/jobs/dataframe_demo.py
```

### 4. Submit a job from your host machine

```bash
docker exec spark-client \
  spark-submit --master spark://spark-master:7077 /opt/spark/jobs/pi_estimation.py
```

---

## Adding Your Own Jobs

1. Drop a `.py` file into `./jobs/`.
2. It is immediately available inside every container at `/opt/spark/jobs/`.
3. Submit it:

```bash
docker exec spark-client \
  spark-submit --master spark://spark-master:7077 /opt/spark/jobs/my_job.py
```

---

## Scaling Workers

```bash
docker compose up --scale spark-worker-1=3 -d
```

---

## Stopping

```bash
docker compose down
```

---

## Project Layout

```
spark-development/
├── docker-compose.yml
├── spark/
│   ├── Dockerfile        # Spark master & worker image
│   └── entrypoint.sh     # Starts master or worker based on SPARK_MODE env var
├── client/
│   └── Dockerfile        # Spark client image (submits jobs)
├── jobs/
│   ├── pi_estimation.py  # Monte Carlo Pi estimation
│   ├── word_count.py     # Classic word count
│   └── dataframe_demo.py # DataFrame API + Spark SQL demo
└── data/                 # Mount point for input/output files
```
