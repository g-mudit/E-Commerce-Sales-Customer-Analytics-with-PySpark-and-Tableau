import os


def export_data(df, export_path):
    """
    Export Gold Layer data for Tableau as CSVs.
    """
    os.makedirs(export_path, exist_ok=True)
    df.toPandas().to_csv(os.path.join(export_path, "sales_gold.csv"), index=False)
