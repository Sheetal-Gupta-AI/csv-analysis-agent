import pandas as pd


class DatasetCache:

    def __init__(self):
        self.cache = {}

    def load(self, file_name: str):

        if file_name not in self.cache:
            self.cache[file_name] = pd.read_csv(file_name)

        return self.cache[file_name]

    def get(self, file_name: str):

        return self.cache.get(file_name)

    def list(self):

        return list(self.cache.keys())

#Create a singleton object for global cache
dataset_cache = DatasetCache()