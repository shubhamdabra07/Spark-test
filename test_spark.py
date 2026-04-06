from pyspark.sql import SparkSession
from pyspark.sql.functions import col

def main():
    # Create Spark session
    spark = SparkSession.builder \
        .appName("TestSparkApp") \
        .getOrCreate()

    # Sample data
    data = [
        ("Shubham", 25, "India"),
        ("Rahul", 30, "India"),
        ("John", 22, "USA"),
        ("Alice", 28, "USA")
    ]

    columns = ["Name", "Age", "Country"]

    # Create DataFrame
    df = spark.createDataFrame(data, columns)

    print("=== Original Data ===")
    df.show()

    # Filter example
    print("=== Age > 25 ===")
    df.filter(col("Age") > 25).show()

    # Group By example
    print("=== Average Age by Country ===")
    df.groupBy("Country") \
      .avg("Age") \
      .show()

    # Stop Spark session
    spark.stop()


if __name__ == "__main__":
    main()