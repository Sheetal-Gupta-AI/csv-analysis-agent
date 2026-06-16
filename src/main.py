from src.services.dataset_cache import dataset_cache
from src.tools.profile_tools import profile_dataset

def main():
    print('CSV Analysis Agent')


    file_name = r"C:\Sheetal\Projects\csv files\users.csv"

    dataset_cache.load(file_name)

    result = profile_dataset.invoke(
        {
            "file_name": file_name
        }
    )

    print(result)

if __name__ == '__main__':
    main()
