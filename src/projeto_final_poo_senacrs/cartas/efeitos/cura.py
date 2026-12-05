from cartas.efeitos.efeito import Efeito




class Cura(Efeito):
    def __init__(self, valor):
        self.__valor = valor

    @property
    def valor(self):
        return self.__valor


    def aplicar(self, dono, adversario=None, atacante=None):
        resultado = dono.curar(self.__valor)
        if resultado:
            return True
        return False

    def descricao(self):
        return f"Recupera {self.__valor} de vida"