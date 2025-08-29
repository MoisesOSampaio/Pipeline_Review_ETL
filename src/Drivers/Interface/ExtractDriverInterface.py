from abc import ABC, abstractmethod
import pandas as pd
class ExtractDriverInterface(ABC):

    @abstractmethod
    def extractData() -> pd.DataFrame:
        pass