FROM bde2020/spark-worker:3.3.0-hadoop3.3

# Java + Spark + Python already included — nothing extra needed.
# Jobs are mounted at runtime via docker-compose volume: ./jobs:/opt/spark/jobs

WORKDIR /opt/spark/jobs

COPY ./*.py /opt/spark/jobs/