import random
from cartas.monstro import Monstro


class Partida():
    def __init__(self, jogador1, jogador2):
        self.__jogador1 = jogador1
        self.__jogador2 = jogador2
        self.__rodada = 0
        self.__primeiro_a_jogar = random.choice([self.__jogador1, self.__jogador2])
        self.__vencedor = None
        self.__cartas_que_atacaram = []
        self.__monstro_jogado = False


    @property
    def jogador1(self):
        return self.__jogador1

    @property
    def rodada(self):
        return self.__rodada
    
    @property
    def vencedor(self):
        return self.__vencedor

    @property
    def monstro_jogado(self):
        return self.__monstro_jogado

    @property
    def cartas_que_atacaram(self):
        return self.__cartas_que_atacaram[:]


    def iniciar(self):
        self.__jogador1.embaralhar_deck()
        self.__jogador2.embaralhar_deck()
        for i in range(5):
            self.__jogador1.comprar_carta()
            self.__jogador2.comprar_carta()

    def executar_turno(self):
        jogador = self.jogador_rodada
        adversario = self.adversario_rodada
        self.__monstro_jogado = False

        for tipo, grupo in jogador.campo.grupos_mosntros_por_tipo().items():
            if len(grupo) >= 2:
                grupo[0].inicio_turno(jogador, grupo)

        resultado_compra = self.compra()
        if not resultado_compra:
            self.terminar_rodada()
            return "O vencedor já foi definido"

        while True:
            carta = jogador.escolher_carta(self)
            if carta == None:
                break
            if isinstance(carta, Monstro) and self.__monstro_jogado:
                continue
            jogou = jogador.jogar_carta(carta)
            if jogou and isinstance(carta, Monstro):
                self.__monstro_jogado = True

        if self.__rodada != 0:
            while True:
                escolha = jogador.escolher_ataque(self)
                if escolha == None:
                    break
                self.combate(escolha[0], escolha[1]);
                if self.vencedor != None:
                    return "O vencedor já foi definido"


        for tipo, grupo in jogador.campo.grupos_mosntros_por_tipo().items():
            if len(grupo) >= 2:
                grupo[0].final_batalha(adversario, grupo)
        
        self.condicao_vitoria()
        self.terminar_rodada()

    def terminar_rodada(self):
        self.__rodada += 1
        self.__cartas_que_atacaram = []

    @property
    def jogador_rodada(self):
        if self.__rodada == 0:
            return self.__primeiro_a_jogar
            
        elif self.__rodada % 2 != 0:
            if self.__primeiro_a_jogar == self.__jogador1:
                return self.__jogador2
            elif self.__primeiro_a_jogar == self.__jogador2:
                return self.__jogador1
        else:
            if self.__primeiro_a_jogar == self.__jogador1:
                return self.__jogador1
            elif self.__primeiro_a_jogar == self.__jogador2:
                return self.__jogador2

                
    @property
    def adversario_rodada(self):
        return self.__jogador1 if self.jogador_rodada == self.__jogador2 else self.__jogador2


    def compra(self):
        if self.__rodada == 0:
            return True
        else:
            resultado = self.jogador_rodada.comprar_carta()
            if not resultado:
                self.__vencedor = self.adversario_rodada
                return False
            return True


    def combate(self, carta, carta_inimiga=None):
        if self.__rodada == 0 or carta in self.__cartas_que_atacaram or (len(self.adversario_rodada.campo.monstros_no_campo) != 0 and carta_inimiga == None):
            return False
 
        if len(self.adversario_rodada.campo.magias_armadilhas_no_campo) > 0:
            armadilha = self.adversario_rodada.usar_armadilha(self, carta)
            if armadilha != None:
                armadilha.ativar(self.adversario_rodada, self.jogador_rodada, carta);
                self.__cartas_que_atacaram.append(carta)
                self.adversario_rodada.mandar_para_cemiterio(armadilha)
                return True


        if len(self.adversario_rodada.campo.monstros_no_campo) == 0:
            self.ataque_direto(carta)
            return True
        else:
            self.ataque_contra_carta(carta, carta_inimiga)
            return True

    def ataque_direto(self, carta):
        self.adversario_rodada.receber_dano(carta.ataque)
        self.condicao_vitoria()
        self.__cartas_que_atacaram.append(carta)

    def ataque_contra_carta(self, carta, carta_inimiga):
        if carta.ataque > carta_inimiga.ataque:
            self.adversario_rodada.receber_dano(carta.ataque - carta_inimiga.ataque)
            self.adversario_rodada.mandar_para_cemiterio(carta_inimiga)
            self.__cartas_que_atacaram.append(carta)
        elif carta.ataque < carta_inimiga.ataque:
            self.jogador_rodada.receber_dano(carta_inimiga.ataque - carta.ataque)
            self.jogador_rodada.mandar_para_cemiterio(carta)
        else:
            self.adversario_rodada.mandar_para_cemiterio(carta_inimiga)
            self.jogador_rodada.mandar_para_cemiterio(carta)
        self.condicao_vitoria()


    def condicao_vitoria(self):
        if self.__jogador1.vida == 0 or self.__jogador2.vida == 0:
            self.__vencedor = self.__jogador2 if self.__jogador1.vida == 0 else self.__jogador1
            return True
        return False