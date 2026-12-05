from carta import Carta



class Armadilha(Carta):
    def __init__(self, nome, efeito):
        super().__init__(nome)
        self.__efeito = efeito


    def descricao(self):
        return f"Carta Armadilha de nome {self.nome} com efeito {self.__efeito.descricao()}"

    def ativar(self, dono, adversario, atacante):
        self.__efeito.aplicar(dono, adversario, atacante)

    def jogar(self, jogador):
        return jogador.campo.colocar_carta_armadilha(self)