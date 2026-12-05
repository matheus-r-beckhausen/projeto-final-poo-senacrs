from cartas.efeitos.efeito import Efeito




class BonusAtaque(Efeito):
    def __init__(self, valor):
        self.__valor = valor

    def aplicar(self, dono, adversario=None, atacante=None):
        carta = dono.escolher_carta_para_bonus()
        if carta != None:
            carta.receber_bonus(self.__valor)
            return True
        return False

    def descricao(self):
        return f"Aumenta {self.__valor} de dano para um monstro no campo"