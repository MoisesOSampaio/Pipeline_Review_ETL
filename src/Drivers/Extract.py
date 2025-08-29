import kaggle
import shutil
import pandas as pd
from src.Drivers.Interface.ExtractDriverInterface import ExtractDriverInterface
class ExtractDriver(ExtractDriverInterface):

    def extractData():
        try:
            data = pd.read_csv("./data/multilingual_mobile_app_reviews_2025.csv")
        except FileNotFoundError:
            kag = kaggle.KaggleApi()
            kag.authenticate()
            data = kag.dataset_download_file(
                dataset="pratyushpuri/multilingual-mobile-app-reviews-dataset-2025",
                file_name="multilingual_mobile_app_reviews_2025.csv"
            )
            shutil.move("multilingual_mobile_app_reviews_2025.csv","./data/multilingual_mobile_app_reviews_2025.csv")
            data = pd.read_csv("./data/multilingual_mobile_app_reviews_2025.csv")
        except Exception as e:
            print(f"Erro na Extração/leitura dos dados: {e}")
        return data
    
        