import pygame
from cartas.monstro import Monstro
from cartas.magia import Magia


def escrever(tela, fonte, texto, x, y):
    imagem = fonte.render(texto, True, (255, 255, 255))
    tela.blit(imagem, (x, y))


def desenhar_carta(tela, fonte, carta, x, y):
    if isinstance(carta, Monstro):
        cor = (200, 150, 60)
        tipo = carta.tipo()
        rodape = f"ATK {carta.ataque}"
    elif isinstance(carta, Magia):
        cor = (60, 170, 110)
        tipo = "Magia"
        rodape = ""
    else:
        cor = (160, 90, 160)
        tipo = "Armadilha"
        rodape = ""

    retangulo = pygame.Rect(x, y, 150, 200)
    pygame.draw.rect(tela, cor, retangulo, border_radius=8)

    palavras = carta.nome.split(" ")
    for i in range(len(palavras)):
        texto = fonte.render(palavras[i], True, (0, 0, 0))
        tela.blit(texto, (x + 15, y + 18 + i * 25))

    texto = fonte.render(tipo, True, (0, 0, 0))
    tela.blit(texto, (x + 15, y + 140))
    texto = fonte.render(rodape, True, (0, 0, 0))
    tela.blit(texto, (x + 15, y + 165))
    return retangulo


def desenhar_fileira(tela, fonte, cartas_campo, quantidade, x, y, cor, cartas):
    for i in range(quantidade):
        zona = pygame.Rect(x + i * 200, y, 150, 200)
        pygame.draw.rect(tela, cor, zona, 2, border_radius=8)
        if i < len(cartas_campo):
            retangulo = desenhar_carta(tela, fonte, cartas_campo[i], x + i * 200, y)
            cartas.append([cartas_campo[i], retangulo])


def desenhar_mesa(tela, fonte, jogador, adversario, mensagem, texto_botao):
    tela.fill((20, 30, 45))
    cartas = []

    escrever(tela, fonte, adversario.nome, 10, 40)
    escrever(tela, fonte, f"{adversario.vida} PV", 10, 70)
    escrever(tela, fonte, jogador.nome, 10, 310)
    escrever(tela, fonte, f"{jogador.vida} PV", 10, 340)

    desenhar_fileira(tela, fonte, adversario.campo.monstros_no_campo, 3, 140, 30, (200, 150, 60), cartas)
    armadilhas = adversario.campo.magias_armadilhas_no_campo
    for i in range(2):
        zona = pygame.Rect(800 + i * 200, 30, 150, 200)
        if i < len(armadilhas):
            pygame.draw.rect(tela, (90, 50, 90), zona, border_radius=8)
        else:
            pygame.draw.rect(tela, (160, 90, 160), zona, 2, border_radius=8)

    desenhar_fileira(tela, fonte, jogador.campo.magias_armadilhas_no_campo, 2, 140, 300, (160, 90, 160), cartas)
    desenhar_fileira(tela, fonte, jogador.campo.monstros_no_campo, 3, 600, 300, (200, 150, 60), cartas)

    mao = jogador.cartas_mao
    passo = 160
    if len(mao) > 7:
        passo = 960 // (len(mao) - 1)
    for i in range(len(mao)):
        retangulo = desenhar_carta(tela, fonte, mao[i], 140 + i * passo, 510)
        cartas.append([mao[i], retangulo])

    texto = fonte.render(mensagem, True, (255, 255, 255))
    tela.blit(texto, (640 - texto.get_width() // 2, 255))

    botao = pygame.Rect(1100, 240, 150, 50)
    pygame.draw.rect(tela, (90, 110, 140), botao, border_radius=8)
    escrever(tela, fonte, texto_botao, botao.x + 15, botao.y + 15)

    pygame.display.flip()
    return cartas, botao
