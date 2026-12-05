from cartas.efeitos.efeito import Efeito




class ComprarCarta(Efeito):
    def __init__(self, qt):
        self.__valor = qt

    def aplicar(self, dono, adversario=None, atacante=None):
        carta = dono.comprar_carta()
        if carta == True:
            return True
        return False


    def descricao(self):
        return f"Compre {self.__valor} carta/as"