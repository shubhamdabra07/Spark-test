from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg

def main():
    # 1. Create Spark session
    spark = SparkSession.builder \
        .appName("Interview PySpark Practice") \
        .getOrCreate()

    # 2. Sample data
    data = [
        ("Shubham", 25, "India"),
        ("Rahul", 30, "India"),
        ("John", 22, "USA"),
        ("Alice", 28, "USA"),
        ("Maria", 35, "Canada")
    ]

    columns = ["Name", "Age", "Country"]

    # 3. Create DataFrame
    df = spark.createDataFrame(data, columns)

    print("=== Original Data ===")
    df.show()

    # 4. Filter: Age > 25
    df_filtered = df.filter(col("Age") > 25)
    print("=== Age > 25 ===")
    df_filtered.show()

    # 5. Select only Name and Country
    df_selected = df.select("Name", "Country")
    print("=== Name & Country ===")
    df_selected.show()

    # 6. Group by Country, compute average age
    df_grouped = df.groupBy("Country").agg(avg("Age").alias("Average_Age"))
    print("=== Average Age by Country ===")
    df_grouped.show()

    # 7. Stop Spark session
    spark.stop()

if __name__ == "__main__":
    main()