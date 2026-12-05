from cartas.monstro import Monstro

class Humano(Monstro):
    def tipo(self):
        return "Humano"

    def inicio_turno(self, jogador, cartas):
        if len(cartas) > 1:
            jogador.comprar_carta()