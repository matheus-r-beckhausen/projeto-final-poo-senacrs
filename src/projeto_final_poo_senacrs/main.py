from partida import Partida
from jogadores.jogador_pygame import JogadorPygame
from jogadores.jogador_computador import JogadorComputador

nome = input("Digite o seu nome: ")

bot = JogadorComputador("Bot")
jogador = JogadorPygame(nome, bot)

partida = Partida(jogador, bot)
partida.iniciar()

while partida.vencedor == None:
    partida.executar_turno()

jogador.mostrar_resultado(partida)
