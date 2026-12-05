from partida import Partida
from jogadores.jogador_humano import JogadorHumano
from jogadores.jogador_computador import JogadorComputador

nome1 = input("Digite o nome do primeiro jogador: ")
jogador1 = JogadorHumano(nome1)
while True:

    resposta = input("Digite 1 para jogar contra o computador, 2 para jogar contra outro jogador ou 0 para sair: ")

    if resposta in ["0", "1", "2"]:
        if resposta == "1":
            jogador2 = JogadorComputador("Bot")

        elif resposta == "2":
            jogador2 = None
            while jogador2 == None:
                nome2 = input("Digite o nome do segundo jogador: ")
                if nome2 == nome1:
                    print("Digite alguma coisa para diferenciar os jogadores pelo nome")
                    continue
                jogador2 = JogadorHumano(nome2)
        else:
            break
    else:
        print("\nDigite somente respostas válidas\n")
        continue




    partida = Partida(jogador1, jogador2)

    partida.iniciar()

    while partida.vencedor == None:
        if partida.rodada == 0:
            print(f"\n\n\nO jogador a começar será o {partida.jogador_rodada.nome}\n")
        else:
            print(f"\n\n\nO jogador da rodada é o {partida.jogador_rodada.nome}\n")
        partida.executar_turno()

    print(partida.vencedor.nome)
    break