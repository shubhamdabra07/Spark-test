from pyspark.sql import SparkSession
from pyspark.sql.functions import col, row_number, avg
from pyspark.sql.window import Window

spark = SparkSession.builder \
    .appName("Window_Join_Practice") \
    .getOrCreate()

# Employee Data
employees = [
    (1, "Shubham", "IT", 50000),
    (2, "Rahul", "IT", 60000),
    (3, "John", "HR", 40000),
    (4, "Alice", "HR", 45000),
    (5, "Maria", "Finance", 70000)
]

emp_columns = ["emp_id", "name", "dept", "salary"]
emp_df = spark.createDataFrame(employees, emp_columns)

# Department Data
departments = [
    ("IT", "Bangalore"),
    ("HR", "Mumbai"),
    ("Finance", "Delhi")
]

dept_columns = ["dept", "location"]
dept_df = spark.createDataFrame(departments, dept_columns)

# 🔹 Join
joined_df = emp_df.join(dept_df, on="dept", how="inner")

print("=== Joined Data ===")
joined_df.show()

# 🔹 Window Function (rank employees by salary within department)
window_spec = Window.partitionBy("dept").orderBy(col("salary").desc())

ranked_df = joined_df.withColumn(
    "rank_in_dept",
    row_number().over(window_spec)
)

print("=== Ranked Within Department ===")
ranked_df.show()

# 🔹 Average salary per department
avg_df = ranked_df.groupBy("dept").agg(avg("salary").alias("avg_salary"))

print("=== Average Salary ===")
avg_df.show()

# 🔹 Cache example
ranked_df.cache()
print("Data cached!")

spark.stop()