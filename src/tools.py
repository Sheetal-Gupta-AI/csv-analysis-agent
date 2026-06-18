import glob
import os
from pathlib import Path

import pandas as pd

DATAFRAME_CACHE = {}


def load_folder(folder_path: str) -> dict:
    """
    Load all CSV files from a folder into memory.

    Purpose:
        Discover all CSV files in a folder and load them
        into the global dataset cache.

    Args:
        folder_path (str):
            Folder containing CSV files.

    Returns:
        dict[str, int | list[str]]


    Raises:
        ValueError:
            If no CSV files are found.
    """

    csv_files = glob.glob(
        os.path.join(folder_path, "*.csv")
    )
    print(f"\nfolder path = {folder_path}\n")
    if not csv_files:
        raise ValueError(
            f"No CSV files found in {folder_path}"
        )

    for file_path in csv_files:
        DATAFRAME_CACHE[file_path] = pd.read_csv(
            file_path
        )
        #print(f"\nfile path stored in cache is {file_path}\n")

    return {
        "datasets_loaded": len(csv_files),
        "files": csv_files
    }

#helper function to get the file path
def get_dataset_path(file_name: str) -> str:

    if file_name in DATAFRAME_CACHE:
        return file_name

    for path in DATAFRAME_CACHE.keys():

        if path.endswith(file_name):
            return path

    raise ValueError(
        f"Dataset not found: {file_name}"
    )



def list_datasets() -> list[str]:
    """
    List all loaded datasets.

    Purpose:
        Return the full path of the datasets currently available for analysis.

    Returns:
        list[str]

     Example:
        [
            "C:\\user_name\\Projects\\csv files\\users.csv",
            "C:\\user_name\\Projects\\csv files\\tool_calls.csv"
        ]
    """
    print("\n tool called list_datasets\n")
    print(f"\nkeys : {list(DATAFRAME_CACHE.keys())}\n")
    return list(DATAFRAME_CACHE.keys())


def profile_dataset(file_name: str) -> dict:
    """
    Generate a structural profile of a dataset.

    Purpose:
        Quickly understand dataset shape,
        schema, and data quality.

    Args:
        file_name (str):
            Dataset filename or cache key.

    Returns:
        dict[str, object]

    Example:
        {
            "row_count": 500,
            "column_count": 4,
            "column_names": [
                "user_id",
                "username",
                "email",
                "plan"
            ],
            "data_types": {
                "user_id": "int64",
                "email": "object"
            },
            "missing_values": {
                "email": 3
            },
            "sample_rows": [...]
        }
    """

    df = get_dataset_path(DATAFRAME_CACHE[file_name])

    return {
        "row_count": len(df),
        "column_count": len(df.columns),
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "sample_rows": df.head(5).to_dict(
            orient="records"
        )
    }


def describe_dataset(file_name: str) -> str:
    """
    Generate descriptive statistics for a dataset.

    Purpose:
        Return the output of pandas describe()
        for quick statistical analysis.

    Args:
        file_name (str):
            Dataset filename or cache key.

    Returns:
        str

    Example:
        count mean std min max
        100 25.4 10.2 1 50
    """
    try:
        file_name = get_dataset_path(
            file_name
        )
    except ValueError as e:
        print(
            f"ERROR: {e}"
        )

        return {
        "error": str(e)
        }
    df = DATAFRAME_CACHE[file_name]

    return str(
        df.describe(include="all")
    )


def analyze_dataset(file_name: str) -> dict:
    """
    Perform exploratory analysis of a dataset.

    Purpose:
        Provide information useful for business
        and data analysis.

    Args:
        file_name (str):
            Dataset filename or cache key.

    Returns:
        dict[str, object]

    Example:
        {
            "row_count": 1000,
            "numeric_columns": [
                "salary",
                "age"
            ],
            "categorical_columns": [
                "department"
            ],
            "missing_values": {
                "salary": 0
            },
            "categorical_summary": {
                "department": {
                    "Engineering": 300,
                    "Sales": 200
                }
            }
        }
    """
    print(f"\n In tool analyze_dataset with file name {file_name}")
    try:
        file_name = get_dataset_path(
            file_name
        )
    except ValueError as e:
        print(
            f"ERROR: {e}"
        )
        return {
            "error": str(e)
        }
    df = DATAFRAME_CACHE[file_name]
    print(f"Analyzing dataset: {file_name}")

    analysis = {}

    analysis["row_count"] = len(df)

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

    analysis["categorical_summary"] = (
        categorical_summary
    )

    return analysis


def discover_relationships() -> list[dict]:
    """
    Discover relationships between datasets.

    Purpose:
        Identify likely primary-key /
        foreign-key relationships.

    Rule:
        A relationship exists when:

        1. Two datasets share a column name.
        2. Parent values are unique.
        3. Every child value exists in parent.

    Returns:
        list[dict[str, str]]

    Example:
        [
            {
                "parent_dataset": "users.csv",
                "child_dataset": "conversations.csv",
                "join_column": "user_id"
            },
            {
                "parent_dataset": "agent_runs.csv",
                "child_dataset": "feedback.csv",
                "join_column": "run_id"
            }
        ]
    """

    relationships = []

    dataset_names = list(
        DATAFRAME_CACHE.keys()
    )

    for dataset_a_name in dataset_names:

        dataset_a_df = (
            DATAFRAME_CACHE[
                dataset_a_name
            ]
        )

        for dataset_b_name in dataset_names:

            if dataset_a_name == dataset_b_name:
                continue

            dataset_b_df = (
                DATAFRAME_CACHE[
                    dataset_b_name
                ]
            )

            common_columns = (
                set(dataset_a_df.columns)
                .intersection(
                    set(dataset_b_df.columns)
                )
            )

            for column in common_columns:

                if (
                        dataset_a_df[column].is_unique
                        and
                        dataset_b_df[column]
                                .isin(
                            dataset_a_df[column]
                        )
                                .all()
                ):

                    relationship = {
                        "parent_dataset":
                            Path(
                                dataset_a_name
                            ).name,
                        "child_dataset":
                            Path(
                                dataset_b_name
                            ).name,
                        "join_column":
                            column
                    }

                    if (
                            relationship
                            not in relationships
                    ):
                        relationships.append(
                            relationship
                        )

    return relationships

def get_related_relationships( file_name: str) -> list[dict]:
    if not file_name:
        return []

    related_relationship = []
    try:
        relationships = (discover_relationships())
        dataset_name = (Path(file_name).name)
        for relationship in relationships:
            if ( Path(relationship["parent_dataset"] ).name == dataset_name   or
                    Path(relationship["child_dataset"]).name == dataset_name):
                related_relationship.append(relationship)

        return related_relationship

    except Exception as e:
        print(
            f"Error discovering "
            f"relationships: {e}"
        )
        return []



def generate_business_summary(file_name: str | None = None) :
    """
    Generate a business-oriented summary of a dataset.

    Purpose:
        Explain what a dataset represents, the key entities
        it contains, important columns, relationships to
        other datasets, and potential business use cases.

    Args:
        file_name (str):
            Full dataset path or dataset filename.

    Returns:
        str

    Example:
        tool_calls.csv tracks every tool invocation
        performed during an agent run.
    """
    if file_name :
        file_name = get_dataset_path(file_name)
        return get_related_relationships(file_name)
    return {
        "datasets": list_datasets(),
        "relationships":
            discover_relationships()
    }


def join_datasets(
        left_dataset: str,
        right_dataset: str
) -> pd.DataFrame:

    left_dataset = get_dataset_path(
        left_dataset
    )

    right_dataset = get_dataset_path(
        right_dataset
    )

    left_df = DATAFRAME_CACHE[
        left_dataset
    ]

    right_df = DATAFRAME_CACHE[
        right_dataset
    ]

    relationships = (
        discover_relationships()
    )

    left_name = (
        Path(left_dataset).name
    )

    right_name = (
        Path(right_dataset).name
    )

    for relationship in relationships:

        parent = Path(
            relationship[
                "parent_dataset"
            ]
        ).name

        child = Path(
            relationship[
                "child_dataset"
            ]
        ).name

        if (
                (parent == left_name
                 and child == right_name)
                or
                (parent == right_name
                 and child == left_name)
        ):

            join_column = (
                relationship[
                    "join_column"
                ]
            )

            return pd.merge(
                left_df,
                right_df,
                on=join_column
            )

    raise ValueError(
        f"No relationship found between "
        f"{left_name} and {right_name}"
    )


def aggregate_dataset(
        dataset_name: str,
        group_by_column: str,
        metric_column: str | None = None,
        aggregation: str = "count"
):

    """
    Aggregate data within a dataset.

    Purpose:
        Use this tool when the user wants summarized,
        grouped, or statistical information rather
        than individual records.

    Typical Questions:
        - How many conversations does each user have?
        - Which tool is used most often?
        - What is the average tool duration by tool?
        - How many feedback records exist per rating?
        - Which category occurs most frequently?
        - What is the maximum duration per tool?
        - What is the average rating by comment type?

    Args:
        dataset_name:
            Dataset name or full path.

        group_by_column:
            Column used to group records.

        metric_column:
            Numeric column used for aggregations
            such as sum, mean, min, or max.

        aggregation:
            Supported values:
                count
                sum
                mean
                min
                max

    Returns:
        List[dict]

    Example 1:
        aggregate_dataset(
            "conversations.csv",
            "user_id"
        )

        Returns conversation count per user.

    Example 2:
        aggregate_dataset(
            "tool_calls.csv",
            "tool_name",
            "duration_ms",
            "mean"
        )

        Returns average duration by tool.

    Example 3:
        aggregate_dataset(
            "feedback.csv",
            "comment_tag"
        )

        Returns count of feedback entries
        by comment type.

    Use this tool whenever the user asks:
        count, total, average, mean, maximum,
        minimum, distribution, breakdown,
        grouped statistics, top categories,
        most frequent values, or summary metrics.
    """

    print("\n tool called aggregate_dataset\n")
    print(
        f"\nIn aggregate_dataset "
        f"dataset={dataset_name} "
        f"group_by={group_by_column} "
        f"metric={metric_column} "
        f"agg={aggregation}"
    )

    try:
        dataset_name = get_dataset_path(dataset_name)
        df = DATAFRAME_CACHE[dataset_name]
        if group_by_column not in df.columns:
            return (
                f"Error: column "
                f"'{group_by_column}' "
                f"not found."
            )
        if aggregation == "count":
            result = (df.groupby(group_by_column)
                .size()
                .reset_index(
                    name="count" )
                .sort_values(
                    "count",
                    ascending=False ) )
            print("\naggregate result =")
            print(result)
            return str(
                result.to_dict(
                    orient="records"))

        if not metric_column:
            return (
                "Error: metric_column "
                "is required for "
                "sum, mean, min, "
                "and max."
            )

        if metric_column not in df.columns:
            return (
                f"Error: column "
                f"'{metric_column}' "
                f"not found."
            )

        grouped = (df.groupby(group_by_column)[metric_column] )

        if aggregation == "sum":
            result = (
                grouped.sum()
                .reset_index())

        elif aggregation == "mean":
            result = (
                grouped.mean()
                .reset_index()
            )

        elif aggregation == "min":
            result = (
                grouped.min()
                .reset_index()
            )

        elif aggregation == "max":
            result = (
                grouped.max()
                .reset_index()
            )

        else:
            return (
                f"Error: unsupported "
                f"aggregation "
                f"'{aggregation}'."
            )

        result = result.sort_values(
            metric_column,
            ascending=False
        )

        if aggregation == "mean":
            result[metric_column] = (
                result[metric_column]
                .round(2)
            )

        print("\naggregate result =")
        print(result)

        return str(
            result.to_dict(
                orient="records"
            )
        )

    except Exception as e:

        print(
            "\naggregate error =",
            str(e)
        )

        return (
            f"Error executing "
            f"aggregation: {e}"
        )












