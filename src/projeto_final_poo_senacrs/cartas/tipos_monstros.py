import pkgutil, importlib
from cartas.monstro import Monstro
import cartas.monstros

for info in pkgutil.iter_modules(cartas.monstros.__path__):
    importlib.import_module("cartas.monstros." + info.name)


def carregar_tipos_monstros():
    monstros = {}
    for monstro in Monstro.__subclasses__():
        monstros[monstro.__name__] = monstro
    return monstros

def listar_tipos():
    nomes = {}
    for tecnico, classe in carregar_tipos_monstros().items():
        nomes[tecnico] = getattr(classe, "NOME", tecnico)
    return nomes






