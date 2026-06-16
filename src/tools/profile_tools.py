from langchain_core.tools import tool

from src.services.dataset_cache import dataset_cache
from src.services.profiler import DatasetProfiler

profiler = DatasetProfiler()


@tool
def profile_dataset(file_name: str) -> dict:
    """
    Profile a dataset and return useful metadata.
    """

    df = dataset_cache.get(file_name)

    if df is None:
        return {
            "error": f"{file_name} not found in cache"
        }

    return profiler.profile(df)