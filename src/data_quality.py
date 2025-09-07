from pyspark.sql.functions import col

def null_check(df, col_list):
    return {c: df.filter(col(c).isNull()).count() for c in col_list}

def unique_key_check(df, key_cols):
    total = df.count()
    distinct = df.select(*key_cols).distinct().count()
    return total == distinct
