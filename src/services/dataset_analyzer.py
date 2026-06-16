import pandas as pd


class DatasetAnalyzer:

    def analyze(self, df: pd.DataFrame) -> dict:

        analysis = {}

        analysis["row_count"] = len(df)

        analysis["column_count"] = len(df.columns)

        analysis["numeric_columns"] = (
            df.select_dtypes(include="number")
            .columns
            .tolist()
        )

        analysis["categorical_columns"] = (
            df.select_dtypes(include="object")
            .columns
            .tolist()
        )

        analysis["missing_values"] = (
            df.isnull()
            .sum()
            .to_dict()
        )

        categorical_summary = {}

        for col in analysis["categorical_columns"]:

            categorical_summary[col] = (
                df[col]
                .value_counts()
                .head(10)
                .to_dict()
            )

        analysis["categorical_summary"] = categorical_summary

        return analysis