from src.Services import ReviewService, ReviewServiceInterface
from src.Repository import ReviewRepository
from src.Drivers.Interface.ExtractDriverInterface import ExtractDriverInterface
class Controller:
    reviewService : ReviewServiceInterface
    driver : ExtractDriverInterface
    
    def __init__(self,service : ReviewServiceInterface, driver : ExtractDriverInterface):
        self.reviewService = service
        self.driver = driver


    def etl(self):
        print('extraindo')
        data = self.driver.extractData()
        service : ReviewServiceInterface = self.reviewService(data,ReviewRepository)
        print('realizando o Tratamento')
        service.removendoDuplicatas()

        service.lidandoComColunasVazias()
        service.convertendoTipagemDados()
        print('Traduzindo as reviews')
        #service.traduzindoReviews()
        print('Carregando os Dados no banco')
        service.inserindoDados()
    

