"""
pi_estimation.py
A simple PySpark job that estimates Pi using Monte Carlo simulation.
Submit with:
    spark-submit --master spark://spark-master:7077 /opt/spark/jobs/pi_estimation.py
"""

import sys
from pyspark.sql import SparkSession
import random


def inside(p):
    x, y = random.random(), random.random()
    return x * x + y * y < 1


def main():
    spark = SparkSession.builder \
        .appName("PiEstimation") \
        .getOrCreate()

    sc = spark.sparkContext
    sc.setLogLevel("WARN")

    num_samples = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000

    print(f"\n>>> Running Pi estimation with {num_samples:,} samples...")

    count = sc.parallelize(range(num_samples)).filter(inside).count()
    pi = 4 * count / num_samples

    print(f"\n>>> Estimated Pi = {pi}")
    print(f">>> Actual    Pi ≈ 3.14159265358979\n")

    spark.stop()


if __name__ == "__main__":
    main()
