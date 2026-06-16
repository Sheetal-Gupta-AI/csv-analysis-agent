from langchain_core.tools import tool

from src.services.dataset_analyzer import DatasetAnalyzer
from src.services.dataset_cache import dataset_cache


@tool
def analyze_dataset(file_name: str):

    """
    Perform higher-level analysis on a dataset.
    """

    df = dataset_cache.get(file_name)

    analyzer = DatasetAnalyzer()

    return analyzer.analyze(df)