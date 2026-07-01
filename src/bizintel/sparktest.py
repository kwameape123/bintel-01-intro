"""src/bizintel/sparktest.py - Verify PySpark installation.

Run with:
    uv run python src/bizintel/sparktest.py
"""

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SparkTest").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

print(f"Spark version: {spark.version}")

data = [(1, "Alice"), (2, "Bob"), (3, "Charlie")]
df = spark.createDataFrame(data, ["id", "name"])
df.show()

spark.stop()
print("PySpark is working.")
