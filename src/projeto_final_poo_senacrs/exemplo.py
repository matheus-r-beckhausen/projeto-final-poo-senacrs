import pygame

def desenhar_carta(tela, fonte, carta, x, y):
    pass


def interface(partida):

    pygame.init()
    tela = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Meu primeiro Pygame")
    fonte = pygame.font.SysFont(None, 28)
    relogio = pygame.time.Clock()

    campos_monstros = ["Monstro 1", "Monstro 2", "Monstro 3"]
    campos_armadilhas = ["Armadilha 1", "Armadilha 2"]
    botoes_campos_monstros = []
    botoes_campos_armadilhas = []
    for i in range(len(campos_monstros)):
        botoes_campos_monstros.append(pygame.Rect(600 + i * 200, 300 , 150, 200))
    for i in range(len(campos_armadilhas)):
        botoes_campos_armadilhas.append(pygame.Rect(140 + i * 200, 300 , 150, 200))


    campos_monstros_adversario = ["Monstro 1 Adversario", "Monstro 2 Adversario", "Monstro 3 Adversario"]
    campos_armadilhas_adversario = ["Armadilha 1 Adversario", "Armadilha 2 Adversario"]
    botoes_campos_monstros_adversario = []
    botoes_campos_armadilhas_adversario = []
    for i in range(len(campos_monstros_adversario)):
        botoes_campos_monstros_adversario.append(pygame.Rect(140 + i * 200, 30 , 150, 200))
    for i in range(len(campos_armadilhas_adversario)):
        botoes_campos_armadilhas_adversario.append(pygame.Rect(800 + i * 200, 30 , 150, 200))



    mensagem = "Clique em uma carta"
    rodando = True
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            if evento.type == pygame.MOUSEBUTTONDOWN:
                for i in range(len(botoes_campos_monstros)):
                    if botoes_campos_monstros[i].collidepoint(evento.pos):
                        mensagem = f"Você clicou em {campos_monstros[i]}"

                for i in range(len(botoes_campos_armadilhas)):
                    if botoes_campos_armadilhas[i].collidepoint(evento.pos):
                        mensagem = f"Você clicou em {campos_armadilhas[i]}"

                for i in range(len(botoes_campos_monstros_adversario)):
                    if botoes_campos_monstros_adversario[i].collidepoint(evento.pos):
                        mensagem = f"Você clicou em {campos_monstros_adversario[i]}"

                for i in range(len(botoes_campos_armadilhas_adversario)):
                    if botoes_campos_armadilhas_adversario[i].collidepoint(evento.pos):
                        mensagem = f"Você clicou em {campos_armadilhas_adversario[i]}"



        tela.fill((20, 30, 45))
        for i in range(len(botoes_campos_monstros)):
            pygame.draw.rect(tela, (200, 150, 60), botoes_campos_monstros[i], border_radius=8)
            texto = fonte.render(campos_monstros[i], True, (0, 0, 0))
            tela.blit(texto, (botoes_campos_monstros[i].x + 15, botoes_campos_monstros[i].y + 18))

        for i in range(len(botoes_campos_armadilhas)):
            pygame.draw.rect(tela, (200, 150, 60), botoes_campos_armadilhas[i], border_radius=8)
            texto = fonte.render(campos_armadilhas[i], True, (0, 0, 0))
            tela.blit(texto, (botoes_campos_armadilhas[i].x + 15, botoes_campos_armadilhas[i].y + 18))


        for i in range(len(botoes_campos_monstros_adversario)):
            pygame.draw.rect(tela, (200, 150, 60), botoes_campos_monstros_adversario[i], border_radius=8)
            texto = fonte.render(campos_monstros_adversario[i], True, (0, 0, 0))
            tela.blit(texto, (botoes_campos_monstros_adversario[i].x + 15, botoes_campos_monstros_adversario[i].y + 18))


        for i in range(len(botoes_campos_armadilhas_adversario)):
            pygame.draw.rect(tela, (200, 150, 60), botoes_campos_armadilhas_adversario[i], border_radius=8)
            texto = fonte.render(campos_armadilhas_adversario[i], True, (0, 0, 0))
            tela.blit(texto, (botoes_campos_armadilhas_adversario[i].x + 15, botoes_campos_armadilhas_adversario[i].y + 18))


        mao = pygame.Rect(140, 510, 800, 200)
        pygame.draw.rect(tela, (255, 70, 70), mao, width=1, border_radius=8)
        cartas_mao = partida.jogador1.cartas_mao
        botoes_cartas_mao = []
        for i in range(len(cartas_mao)):
            botoes_cartas_mao.append(pygame.Rect(600 + i * 200, 600 , 150, 200))

        for i in range(len(botoes_cartas_mao)):
            pygame.draw.rect(tela, (200, 150, 60), botoes_cartas_mao[i], border_radius=8)
            texto = fonte.render(cartas_mao[i].descricao(), True, (0, 0, 0))
            tela.blit(texto, (botoes_cartas_mao[i].x + 15, botoes_cartas_mao[i].y + 18))



        

        texto = fonte.render(mensagem, True, (255, 255, 255))
        x = 640 - texto.get_width() // 2
        y = 255
        tela.blit(texto, (x, y))


        pygame.display.flip()
        relogio.tick(30)




    pygame.quit()

