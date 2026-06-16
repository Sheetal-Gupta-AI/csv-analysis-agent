import pandas as pd

class DatasetProfiler:

    def profile(self, df: pd.DataFrame) -> dict:
        return {
            "row_count" : len(df),
            "column_count": len(df.columns),
            "column_names": df.columns.tolist(),
            "data_types": df.dtypes.astype(str).to_dict(),
            "missing_values": df.isnull().sum().to_dict(),
            "sample_rows": df.head(5).to_dict(orient="records")
            }