from pyspark.sql.functions import col


def clean_data(spark, input_path, output_path):
    """
    Clean raw data (remove nulls, duplicates, standardize formats).
    Save as Silver Layer.
    """
    df = spark.read.parquet(input_path)

    df = df.dropna(subset=["Invoice", "StockCode", "Description",
                   "Quantity", "InvoiceDate", "Price", "Customer ID", "Country"])
    df = df.filter((col("Quantity") > 0) & (col("Price") > 0))
    df = df.dropDuplicates()

    df.write.mode("overwrite").parquet(output_path)
    return df
