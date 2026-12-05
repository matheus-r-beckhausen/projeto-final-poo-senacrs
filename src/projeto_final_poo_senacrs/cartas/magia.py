from carta import Carta



class Magia(Carta):
    def __init__(self, nome, efeito):
        super().__init__(nome)
        self.__efeito = efeito

    @property
    def efeito(self):
        return self.__efeito

    def descricao(self):
        return f"Carta Magia de nome {self.nome} com efeito {self.__efeito.descricao()}"

    def jogar(self, jogador):
        resposta = self.__efeito.aplicar(jogador)
        if resposta:
            jogador.mandar_para_cemiterio(self)
            return True
        return False