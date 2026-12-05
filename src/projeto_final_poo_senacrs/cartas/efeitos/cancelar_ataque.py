from cartas.efeitos.efeito import Efeito




class CancelarAtaque(Efeito):


    def aplicar(self, dono, adversario=None, atacante=None):
        pass



    def descricao(self):
        return "Cancela um ataque do adversário"