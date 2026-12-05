from cartas.efeitos.efeito import Efeito




class ContraAtaque(Efeito):


    def aplicar(self, dono, adversario=None, atacante=None):
        adversario.mandar_para_cemiterio(atacante)


    def descricao(self):
        return "Destroi a carta atacante do adversário"