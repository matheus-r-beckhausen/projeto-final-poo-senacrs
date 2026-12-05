from jogador import Jogador
from cartas.monstro import Monstro
from cartas.efeitos.cura import Cura
from cartas.armadilha import Armadilha




class JogadorComputador(Jogador):
    def __init__(self, nome):
        super().__init__(nome)
        self.__cartas_tentadas = []
        self.__monstros_que_atacaram = []



    def resetar_cartas_tentadas(self):
        self.cartas_tentadas = []


    def escolher_carta(self, partida):
        monstro = None
        armadilha = None
        magia = None
        for carta in self.cartas_mao:
            if carta in self.__cartas_tentadas:
                continue
            if isinstance(carta, Monstro):
                if monstro == None or carta.ataque > monstro.ataque:
                    monstro = carta
            elif isinstance(carta, Armadilha):
                armadilha = carta
            else:
                if isinstance(carta.efeito, Cura) and (self.vida_maxima - self.vida) < carta.efeito.valor:
                    continue
                magia = carta
        
        if monstro != None:
            escolhida = monstro
        elif armadilha != None:
            escolhida = armadilha
        else:
            escolhida = magia

        if escolhida == None:
            self.__cartas_tentadas = []
            return None

        self.__cartas_tentadas.append(escolhida)
        return escolhida


        


    def escolher_ataque(self, partida):
        inimigos = partida.adversario_rodada.campo.monstros_no_campo
        for carta in self.campo.monstros_no_campo:
            if carta in self.__monstros_que_atacaram:
                continue
            if len(inimigos) == 0:
                self.__monstros_que_atacaram.append(carta)
                return [carta, None]
            alvo = None
            for carta_inimiga in inimigos:
                if carta.ataque > carta_inimiga.ataque:
                    if alvo == None or carta_inimiga.ataque < alvo.ataque:
                        alvo = carta_inimiga
            if alvo != None:
                self.__monstros_que_atacaram.append(carta)
                return [carta, alvo]

        self.__monstros_que_atacaram = []
        return None




    def escolher_carta_para_bonus(self):
        melhor = None
        for carta in self.campo.monstros_no_campo:
            if melhor == None or carta.ataque > melhor.ataque:
                melhor = carta
        return melhor




    def usar_armadilha(self, partida, atacante):
        if len(self.campo.magias_armadilhas_no_campo) > 0:
            return self.campo.magias_armadilhas_no_campo[0]
        return None