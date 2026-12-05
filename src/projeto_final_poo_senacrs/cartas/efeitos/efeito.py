from abc import ABC, abstractmethod





class Efeito(ABC):

    @abstractmethod
    def aplicar(self, dono, adversario=None, atacante=None):
        pass


    @abstractmethod
    def descricao(self):
        pass