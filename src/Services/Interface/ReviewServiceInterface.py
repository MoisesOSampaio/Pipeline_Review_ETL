from abc import abstractmethod, ABC

class ReviewServiceInterface(ABC):

    @abstractmethod
    def removendoDuplicatas():
        pass

    @abstractmethod
    def convertendoTipagemDados():
        pass
    
    @abstractmethod
    def lidandoComColunasVazias(self) -> None:
        pass

    @abstractmethod
    def traduzindoReviews():
        pass

    @abstractmethod
    def inserindoDados(self) -> None:
        pass
