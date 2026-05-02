"""
dataframe_demo.py
Demonstrates DataFrame operations and SQL queries with PySpark.
Submit with:
    spark-submit --master spark://spark-master:7077 /opt/spark/jobs/dataframe_demo.py
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, max, min, count


def main():
    spark = SparkSession.builder \
        .appName("DataFrameDemo") \
        .master("spark://spark-master:7077") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("WARN")

    # Create a sample employee dataset
    employees = [
        (1, "Alice",   "Engineering", 95000),
        (2, "Bob",     "Engineering", 88000),
        (3, "Carol",   "Marketing",   72000),
        (4, "Dave",    "Marketing",   68000),
        (5, "Eve",     "Engineering", 102000),
        (6, "Frank",   "HR",          61000),
        (7, "Grace",   "HR",          64000),
        (8, "Heidi",   "Marketing",   75000),
        (9, "Ivan",    "Engineering", 91000),
        (10, "Judy",   "HR",          59000),
    ]

    schema = ["id", "name", "department", "salary"]
    df = spark.createDataFrame(employees, schema)

    print("\n>>> Full Employee Table:")
    df.show()

    print(">>> Department Summary (avg / max / min salary, headcount):")
    df.groupBy("department").agg(
        avg("salary").alias("avg_salary"),
        max("salary").alias("max_salary"),
        min("salary").alias("min_salary"),
        count("id").alias("headcount"),
    ).orderBy("avg_salary", ascending=False).show()

    # Register as SQL temp view
    df.createOrReplaceTempView("employees")

    print(">>> Top earners per department (SQL):")
    spark.sql("""
        SELECT department, name, salary
        FROM (
            SELECT *, RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS rnk
            FROM employees
        )
        WHERE rnk = 1
        ORDER BY salary DESC
    """).show()

    spark.stop()


if __name__ == "__main__":
    main()

