from cartas.efeitos.cura import Cura
from cartas.efeitos.contra_ataque import ContraAtaque
from cartas.efeitos.cancelar_ataque import CancelarAtaque
from cartas.efeitos.bonus_ataque import BonusAtaque
from cartas.efeitos.comprar_carta import ComprarCarta
from deck import Deck
from cartas.magia import Magia
from cartas.armadilha import Armadilha
from cartas.tipos_monstros import carregar_tipos_monstros

MONSTROS = [
    ("Demonio", "Vampiro", 400),
    ("Demonio", "Cavaleiro Negro", 500),
    ("Demonio", "Sucubus", 400),
    ("Demonio", "Múmia", 400),
    ("Demonio", "Vampiro", 400),
    ("Demonio", "Cavaleiro Negro", 500),
    ("Fada", "Aqua", 400),
    ("Fada", "Aqua", 400),
    ("Fada", "", 400),
    ("Fada", "", 400),
    ("Humano", "Cavaleiro", 500),
    ("Zumbi", "Lich", 600),
    ("Zumbi", "Horda Zumbi", 500),
    ("Humano", "Cavaleiro", 500),
    ("Humano", "Rei", 700),
    ("Humano", "Estrategista", 600),
    ("Humano", "Mago", 600),
    ("Zumbi", "Lich", 600),
    ("Zumbi", "Horda Zumbi", 500),
    ("Zumbi", "Cavalo Zumbi", 400),
    ("Zumbi", "Zumbi", 400)
]


MAGIAS = [("Poção de Cura", Cura, 300), ("Lâmina Flamejante", BonusAtaque, 200), ("Poção de Cura", Cura, 300), ("Lâmina Flamejante", BonusAtaque, 200), ("Pote da ganância", ComprarCarta, 1)]
ARMADILHAS = [("Escudo Refletor", CancelarAtaque), ("Contra Ataque", ContraAtaque), ("Escudo Refletor", CancelarAtaque), ("Contra Ataque", ContraAtaque)]



def montar_deck():
    tipos = carregar_tipos_monstros()
    cartas = []
    for tipo, nome, atk in MONSTROS:
        classe = tipos[tipo]
        monstro = classe(nome, atk)
        cartas.append(monstro)

    for nome, efeito, valor in MAGIAS:
        magia = Magia(nome, efeito(valor))
        cartas.append(magia)

    for nome, efeito in ARMADILHAS:
        armadilha = Armadilha(nome, efeito())
        cartas.append(armadilha)
    
    return Deck(cartas)