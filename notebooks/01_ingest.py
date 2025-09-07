from pyspark.sql import SparkSession
from pyspark.sql.functions import to_date
from src.config import RAW_PATH

spark = SparkSession.builder.appName('churn_ingest').getOrCreate()

customers_df = spark.read.option('header',True).csv('data/raw/customers_sample.csv')
transactions_df = spark.read.option('header',True).csv('data/raw/transactions_sample.csv')
activity_df = spark.read.option('header',True).csv('data/raw/activity_sample.csv')

customers_df = customers_df.withColumn('signup_date', to_date('signup_date', 'yyyy-MM-dd'))
transactions_df = transactions_df.withColumn('txn_date', to_date('txn_date', 'yyyy-MM-dd'))
activity_df = activity_df.withColumn('event_date', to_date('event_date','yyyy-MM-dd'))

customers_df.write.format('delta').mode('overwrite').save(str(RAW_PATH) + '/customers')
transactions_df.write.format('delta').mode('overwrite').save(str(RAW_PATH) + '/transactions')
activity_df.write.format('delta').mode('overwrite').save(str(RAW_PATH) + '/activity')
