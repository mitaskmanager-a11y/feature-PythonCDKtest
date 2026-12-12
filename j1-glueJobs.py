# glue csv into parquet

import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# Get Glue job arguments
args = getResolvedOptions(sys.argv, ['JOB_NAME'])

# Initialize Glue
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Input CSV
input_path = "s3://athena-21oct26/food_nutrient.csv"

# Output Parquet location
output_path = "s3://dev-stpo2-s3-spark-sql-01/parquet/"

# Read CSV
df = spark.read \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .csv(input_path)

# Write as Parquet
df.write \
    .mode("overwrite") \
    .parquet(output_path)

print("CSV successfully converted to Parquet")
print("Input :", input_path)
print("Output:", output_path)

job.commit()