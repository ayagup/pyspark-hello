"""
word_count.py
A classic Word Count PySpark job.
Submit with:
    spark-submit --master spark://spark-master:7077 /opt/spark/jobs/word_count.py
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, lower, col


def main():
    spark = SparkSession.builder \
        .appName("WordCount") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("WARN")

    # Sample in-memory dataset (replace with a file path if needed)
    data = [
        ("Apache Spark is a unified analytics engine for large scale data processing",),
        ("Spark provides an interface for programming entire clusters",),
        ("PySpark is the Python API for Apache Spark",),
        ("Spark supports SQL queries streaming data machine learning and graph processing",),
        ("Docker Compose makes it easy to run multi container applications",),
    ]

    df = spark.createDataFrame(data, ["sentence"])

    word_counts = df.select(
        explode(split(lower(col("sentence")), r"\s+")).alias("word")
    ).groupBy("word").count().orderBy("count", ascending=False)

    print("\n>>> Word Count Results:")
    word_counts.show(20, truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()
