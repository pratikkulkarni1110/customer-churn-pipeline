import pytest
from pyspark.sql import SparkSession

@pytest.fixture(scope="module")
def spark():
    return SparkSession.builder.master("local[2]").appName("pytest-pyspark").getOrCreate()

def test_customers_schema(spark):
    df = spark.read.option("header", True).csv("data/raw/customers_sample.csv")
    assert "customer_id" in df.columns
    assert "signup_date" in df.columns
