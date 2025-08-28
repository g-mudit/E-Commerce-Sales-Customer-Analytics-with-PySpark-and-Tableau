
from pyspark.sql import SparkSession
from ingestion import ingest_data
from cleaning import clean_data
from transformations import transform_data
from export import export_data


def main():
    spark = SparkSession.builder.appName(
        "SalesAnalyticsPipeline").getOrCreate()

    raw_path = "data/raw/oml.csv"
    bronze_path = "data/bronze/online_retail"
    silver_path = "data/silver/online_retail"
    gold_path = "data/gold/online_retail"
    export_path = "data/exports/"

    print(" Ingesting data...")
    ingest_data(spark, raw_path, bronze_path)

    print(" Cleaning data...")
    clean_data(spark, bronze_path, silver_path)

    print(" Transforming data...")
    df_gold = transform_data(spark, silver_path, gold_path)

    print(" Exporting for Tableau...")
    export_data(df_gold, export_path)

    print("Pipeline completed. Data ready for Tableau.")


if __name__ == "__main__":
    main()

# from pyspark.sql import SparkSession
# from ingestion import ingest_data
# from cleaning import clean_data
# from transformations import transform_data
# from export import export_data
# import os

# BASE_DIR = os.path.dirname(os.path.dirname(
#     os.path.abspath(__file__)))  # project root
# print(BASE_DIR)


# def main():
#     spark = SparkSession.builder \
#         .appName("SalesAnalyticsPipeline") \
#         .config("spark.sql.warehouse.dir", "/tmp") \
#         .config("spark.hadoop.fs.file.impl", "org.apache.hadoop.fs.LocalFileSystem") \
#         .getOrCreate()

#     raw_path = os.path.join(BASE_DIR, "data/raw/OnlineRetail.csv")
#     bronze_path = os.path.join(BASE_DIR, "data/bronze")
#     silver_path = os.path.join(BASE_DIR, "data/silver")
#     gold_path = os.path.join(BASE_DIR, "data/gold")
#     export_path = os.path.join(BASE_DIR, "data/exports/sales_gold.csv")

#     print(" Ingesting data...")
#     ingest_data(spark, raw_path, bronze_path)

#     print(" Cleaning data...")
#     clean_data(spark, bronze_path, silver_path)

#     print(" Transforming data...")
#     df_gold = transform_data(spark, silver_path, gold_path)

#     print(" Exporting for Tableau...")
#     export_data(df_gold, export_path)

#     print(" Pipeline completed. Data ready for Tableau.")


# if __name__ == "__main__":
#     main()
