from src.Repository.Interface import ReviewRepositoryInterface
from sqlalchemy.engine import create_engine
from dotenv import load_dotenv
import pandas as pd
import os
class ReviewRepository(ReviewRepositoryInterface):

    def inserindoValoresNoBanco(data : pd.DataFrame):
        load_dotenv()
        stringConexao = f'mysql+pymysql://{os.getenv("USER")}:{os.getenv("PASSWORD")}@{os.getenv("HOST")}:{os.getenv("PORT")}/{os.getenv("DATABASE")}'

        engine = create_engine(stringConexao)
        try:
            data.to_sql('app_review',con=engine,index=False,if_exists='append')
        except Exception as e:
            print(f"Erro na hora da inserção dos dados: {e}")