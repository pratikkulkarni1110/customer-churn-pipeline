from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as _sum, countDistinct, avg, when, lit
from src.config import RAW_PATH, TABLES

spark = SparkSession.builder.appName('churn_transform').getOrCreate()

customers = spark.read.format('delta').load(str(RAW_PATH) + '/customers')
transactions = spark.read.format('delta').load(str(RAW_PATH) + '/transactions')
activity = spark.read.format('delta').load(str(RAW_PATH) + '/activity')

transactions = transactions.withColumn('amount', col('amount').cast('double')).filter(col('status') == 'success')

txn_agg = transactions.groupBy('customer_id').agg(
    _sum('amount').alias('total_spend'),
    countDistinct('txn_id').alias('txn_count'),
    avg('amount').alias('avg_txn_amount')
)

activity_agg = activity.groupBy('customer_id').agg(
    countDistinct('event_id').alias('event_count'),
    avg('duration_seconds').alias('avg_session_duration')
)

features = customers.join(txn_agg, 'customer_id', 'left').join(activity_agg, 'customer_id', 'left')
features = features.fillna({'total_spend':0,'txn_count':0,'avg_txn_amount':0,'event_count':0,'avg_session_duration':0})

features = features.withColumn('churn_label', when(col('txn_count') == 0, lit(1)).otherwise(lit(0)))

features.write.format('delta').mode('overwrite').save(TABLES['churn_features'])
