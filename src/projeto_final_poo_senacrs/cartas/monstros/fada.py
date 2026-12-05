from cartas.monstro import Monstro

class Fada(Monstro):
    def tipo(self):
        return "Fada"

    def inicio_turno(self, jogador, cartas):
        if len(cartas) > 1:
            jogador.curar(200)