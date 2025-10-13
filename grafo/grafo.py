from .vertice import Vertice
from .arista import Arista

class Grafo:
    def __init__(self, dirigido=False):
        self.vertices = {}
        self.aristas = []
        self.dirigido = dirigido
        self.contador_id_vert = 0
        self.contador_id_ari = 0
    
    def agregar_vertice(self, etiqueta=None, datos=None):
        vertice_id = self.contador_id_vert
        vertice = Vertice(vertice_id, etiqueta, datos)
        self.vertices[vertice_id] = vertice
        self.contador_id_vert += 1
        return vertice_id
    
    def agregar_arista(self, origen, destino, peso=1, etiqueta=None):

        arista_id = self.contador_id_ari

        if origen not in self.vertices or destino not in self.vertices:
            raise ValueError("Vértices no existen")
        
        arista = Arista(arista_id, origen, destino, peso, self.dirigido, etiqueta)
        self.aristas.append(arista)
        self.contador_id_ari += 1
        
        # Agregar vecinos
        self.vertices[origen].agregar_vecino(destino, peso, self.dirigido)
        if not self.dirigido:
            self.vertices[destino].agregar_vecino(origen, peso, False)
    
    def eliminar_vertice(self, vertice_id):
        if vertice_id in self.vertices:
            # Eliminar aristas relacionadas
            self.aristas = [a for a in self.aristas 
                          if a.origen != vertice_id and a.destino != vertice_id]
            del self.vertices[vertice_id]
    
    def eliminar_arista(self, origen, destino):
        self.aristas = [a for a in self.aristas 
                       if not (a.origen == origen and a.destino == destino)]
    
    def obtener_vertice(self, vertice_id):
        return self.vertices.get(vertice_id)
    
    def obtener_vertices(self):
        return list(self.vertices.values())
    
    def obtener_aristas(self):
        return self.aristas
    
    def existe_arista(self, origen, destino):
        return any(a.origen == origen and a.destino == destino 
                  for a in self.aristas)
    
    def obtener_vecinos(self, vertice_id):
        vertice = self.obtener_vertice(vertice_id)
        return vertice.vecinos if vertice else set()
    
    def __str__(self):
        tipo = "Digrafo" if self.dirigido else "Grafo"
        return f"{tipo} con {len(self.vertices)} vértices y {len(self.aristas)} aristas"