from jogador import Jogador



class JogadorHumano(Jogador):


    def escolher_carta(self, partida):
        print(f"{partida.adversario_rodada.vida}\n")
        print("Mostros do campo adiversário: \n")
        for i in range(len(partida.adversario_rodada.campo.monstros_no_campo)):
            print(f"{partida.adversario_rodada.campo.monstros_no_campo[0 + i].descricao()}")
        print()
        while True:
            cartas = []
            for i in range(len(self.cartas_mao)):
                print(f"{i + 1} - {self.cartas_mao[0 + i].descricao()}")
                cartas.append(str(i + 1))
            print()
            resultado = input("Qual carta deseja escolher, digite zero para passar: ")
            if resultado.strip() == "0":
                return None
            elif resultado in cartas:
                return self.cartas_mao[int(resultado) - 1]
            else:
                print("Digite um número válido")
                continue
            



    def escolher_ataque(self, partida):
        print("\n\n===========")
        print("==Batalha==")
        print("===========\n\n")
        while True:
            cartas = []
            carta = None
            if len(self.campo.monstros_no_campo) == 0:
                return None
            print()
            for i in range(len(self.campo.monstros_no_campo)):
                print(f"{i + 1} - {self.campo.monstros_no_campo[0 + i].descricao()}")
                cartas.append(str(i + 1))
            resultado = input("Qual carta deseja escolher para atacar, digite zero para rejeitar: ")
            if resultado.strip() == "0":
                return None
            elif resultado in cartas:
                carta = self.campo.monstros_no_campo[int(resultado) - 1]
            else:
                print("Digite um número válido")
                continue
            cartas = []
            print()
            if len(partida.adversario_rodada.campo.monstros_no_campo) == 0:
                resposta = input("Deseja atacar o adversário? (Responda sim ou sair para rejeitar)\n")
                if resposta.strip().lower() == "sim":
                    return [carta, None]
                elif resposta == "sair":
                    return None
                else:
                    print("Digite uma resposta válida")
                    continue
            print()
            for i in range(len(partida.adversario_rodada.campo.monstros_no_campo)):
                print(f"{i + 1} - {partida.adversario_rodada.campo.monstros_no_campo[0 + i].descricao()}")
                cartas.append(i + 1)

            resposta = input("Qual carta deseja atacar? (Digite o numero da carta ou sair para rejeitar)\n")
            if resposta == "sair":
                return None
            try:
                resposta = int(resposta)
                if resposta in cartas:
                    return [carta, partida.adversario_rodada.campo.monstros_no_campo[resposta - 1]]
                elif resposta > len(partida.adversario_rodada.campo.monstros_no_campo) or resposta < 1:
                    print("Digite um número válido")
                    continue
                return None
            except:
                print("Digite somente números")
                continue



    def escolher_carta_para_bonus(self):
        while True:
            cartas = []
            if len(self.campo.monstros_no_campo) == 0:
                return None
            print()
            for i in range(len(self.campo.monstros_no_campo)):
                print(f"{i + 1} - {self.campo.monstros_no_campo[0 + i].descricao()}")
                cartas.append(str(i + 1))
            resultado = input("Qual carta deseja escolher para aumentar o dano, digite zero para rejeitar: ")
            if resultado.strip() == "0":
                return None
            elif resultado in cartas:
                return self.campo.monstros_no_campo[int(resultado) - 1]
            else:
                print("Digite um número válido")
                continue


    def usar_armadilha(self, partida, atacante):
        while True:
            cartas = []
            if len(self.campo.magias_armadilhas_no_campo) == 0:
                return None
            print()
            for i in range(len(self.campo.magias_armadilhas_no_campo)):
                print(f"{i + 1} - {self.campo.magias_armadilhas_no_campo[0 + i].descricao()}")
                cartas.append(str(i + 1))
            resultado = input("Qual carta deseja escolher para defender, digite zero para rejeitar: ")
            if resultado.strip() == "0":
                return None
            elif resultado in cartas:
                return self.campo.magias_armadilhas_no_campo[int(resultado) - 1]
            else:
                print("Digite um número válido")
                continue