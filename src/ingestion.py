def ingest_data(spark, input_path, output_path):
    """
    Ingest raw CSV data into parquet (Bronze Layer).
    """
    df = spark.read.option("header", True).option(
        "inferSchema", True).csv(input_path)
    df.write.mode("overwrite").parquet(output_path)
    return df
