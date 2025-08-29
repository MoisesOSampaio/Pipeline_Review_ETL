from src.Services.Interface import ReviewServiceInterface
from src.Repository import ReviewRepository, ReviewRepositoryInterface
import pandas as pd
from deep_translator import GoogleTranslator
class ReviewService(ReviewServiceInterface):
    
    data : pd.DataFrame
    reviewRepository : ReviewRepositoryInterface

    def __init__(self,data : pd.DataFrame, repository : ReviewRepositoryInterface):
        self.data = data
        self.reviewRepository = repository

    def removendoDuplicatas(self) -> None:
        self.data.drop_duplicates()

    def convertendoTipagemDados(self) -> None:
        self.data['user_id'] = self.data['user_id'].astype(int)
        self.data['rating'] = self.data['rating'].astype(float)
        self.data['num_helpful_votes'] = self.data['num_helpful_votes'].astype(int)
        self.data['user_age'] = self.data['user_age'].astype(int)
        

    def lidandoComColunasVazias(self) -> None:
        self.data["rating"] = self.data["rating"].fillna(0.0)
        self.data["user_gender"] = self.data["user_gender"].fillna("Prefer not to say")


    def __traduzirReview(self,text, targetLanguage = 'en'):
        print(1)
        if not isinstance(text, str):
            return text
        try: 
            translated = GoogleTranslator(source='auto', target=targetLanguage).translate(text)
            return translated
        except Exception as e:
            print(f"Erro ao traduzir o {text} - Erro: {e}")
    
    def traduzindoReviews(self):
        self.data['translated_review'] = self.data['review_text'].apply(self.__traduzirReview)

    def inserindoDados(self):
        self.reviewRepository.inserindoValoresNoBanco(self.data)