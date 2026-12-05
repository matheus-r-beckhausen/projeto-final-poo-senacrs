from cartas.monstro import Monstro

class Zumbi(Monstro):
    def tipo(self):
        return "Zumbi"

    def final_batalha(self, adversario, cartas):
        if len(cartas) > 1:
            for carta in cartas:
                adversario.receber_dano(100)