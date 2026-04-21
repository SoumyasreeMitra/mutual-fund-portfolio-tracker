from pyspark.sql import SparkSession

# create session
spark = SparkSession.builder.appName("MF Analysis").getOrCreate()

# load dataset
df = spark.read.csv("processed_data/nav_cleaned.csv", header=True, inferSchema=True)

# basic aggregation
df.groupBy("scheme_name").avg("nav").show()

spark.stop()