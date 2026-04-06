from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("DataFrame_Approach") \
    .getOrCreate()

# Sample data
data = [
    ("Shubham", 25),
    ("Rahul", 30),
    ("John", 22),
    ("Alice", 28)
]

columns = ["name", "age"]

df = spark.createDataFrame(data, columns)

print("=== Original Data ===")
df.show()

# Add new column (age * 2)
df2 = df.withColumn(
    "age_double",          # New column name
    col("ages") * 2         # Transformation logic
)

print("=== With age_double Column ===")
df2.show()

spark.stop()