import pygame
from jogador import Jogador
from cartas.monstro import Monstro
from cartas.armadilha import Armadilha
from tela import desenhar_mesa


class JogadorPygame(Jogador):
    def __init__(self, nome, adversario):
        super().__init__(nome)
        self.__adversario = adversario
        pygame.init()
        self.__tela = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Duelo de Cartas")
        self.__fonte = pygame.font.SysFont(None, 28)
        self.__relogio = pygame.time.Clock()


    def esperar_clique(self, mensagem, clicaveis, texto_botao):
        while True:
            cartas, botao = desenhar_mesa(self.__tela, self.__fonte, self, self.__adversario, mensagem, texto_botao)
            self.__relogio.tick(30)
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if evento.type == pygame.MOUSEBUTTONDOWN:
                    if botao.collidepoint(evento.pos):
                        return None
                    for i in range(len(cartas) - 1, -1, -1):
                        carta, retangulo = cartas[i]
                        if retangulo.collidepoint(evento.pos) and carta in clicaveis:
                            return carta


    def escolher_carta(self, partida):
        mensagem = "Sua vez: clique numa carta da mão para jogar"
        while True:
            carta = self.esperar_clique(mensagem, self.cartas_mao, "Encerrar")
            if isinstance(carta, Monstro) and partida.monstro_jogado:
                mensagem = "Você já jogou um monstro neste turno!"
            elif isinstance(carta, Monstro) and len(self.campo.monstros_no_campo) == 3:
                mensagem = "Seu campo de monstros está cheio!"
            elif isinstance(carta, Armadilha) and len(self.campo.magias_armadilhas_no_campo) == 2:
                mensagem = "Seu campo de armadilhas está cheio!"
            else:
                return carta


    def escolher_ataque(self, partida):
        mensagem = "Batalha: clique num monstro seu para atacar"
        while True:
            if len(self.campo.monstros_no_campo) == 0:
                return None
            atacante = self.esperar_clique(mensagem, self.campo.monstros_no_campo, "Encerrar")
            if atacante == None:
                return None
            if atacante in partida.cartas_que_atacaram:
                mensagem = f"{atacante.nome} já atacou neste turno!"
                continue

            inimigos = partida.adversario_rodada.campo.monstros_no_campo
            if len(inimigos) == 0:
                return [atacante, None]

            alvo = self.esperar_clique(f"Clique no monstro que {atacante.nome} vai atacar", inimigos, "Voltar")
            if alvo == None:
                mensagem = "Batalha: clique num monstro seu para atacar"
                continue
            return [atacante, alvo]


    def escolher_carta_para_bonus(self):
        return self.esperar_clique("Clique no monstro que vai receber o bônus", self.campo.monstros_no_campo, "Cancelar")


    def usar_armadilha(self, partida, atacante):
        return self.esperar_clique(f"{atacante.nome} vai atacar! Clique numa armadilha para usar", self.campo.magias_armadilhas_no_campo, "Não usar")


    def mostrar_resultado(self, partida):
        self.esperar_clique(f"Fim de jogo! {partida.vencedor.nome} venceu!", [], "Sair")
        pygame.quit()
