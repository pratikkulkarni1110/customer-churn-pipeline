from pyspark.sql import SparkSession
from src.data_quality import null_check, unique_key_check
from src.config import TABLES

spark = SparkSession.builder.appName('churn_validation').getOrCreate()
features = spark.read.format('delta').load(TABLES['churn_features'])

print('Null check:', null_check(features, ['customer_id','city','age']))
print('Unique key check:', unique_key_check(features, ['customer_id']))
