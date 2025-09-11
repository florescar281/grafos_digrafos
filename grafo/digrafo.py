from .grafo import Grafo

class Digrafo(Grafo):
    def __init__(self):
        super().__init__(dirigido=True)
    
    def agregar_arista_dirigida(self, origen, destino, peso=1):
        return super().agregar_arista(origen, destino, peso)