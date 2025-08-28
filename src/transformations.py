from pyspark.sql.functions import col, sum as _sum, countDistinct, to_date


def transform_data(spark, input_path, output_path):
    """
    Transform cleaned data into Gold Layer (aggregations).
    Example: Daily sales by country & product.
    """
    df = spark.read.parquet(input_path)

    df = df.withColumn("InvoiceDay", to_date(col("InvoiceDate")))

    agg_df = (
        df.withColumn("Revenue", col("Quantity") * col("Price"))
          .groupBy("InvoiceDay", "Country", "StockCode", "Description")
          .agg(
              _sum("Quantity").alias("TotalQuantity"),
              _sum("Revenue").alias("TotalRevenue"),
              countDistinct("Customer ID").alias("UniqueCustomers")
        )
    )

    agg_df.write.mode("overwrite").parquet(output_path)
    return agg_df
