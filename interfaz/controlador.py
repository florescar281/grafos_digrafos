from grafo.grafo import Grafo
from grafo.digrafo import Digrafo
from grafo.algoritmos import AlgoritmosGrafos

class ControladorGrafo:
    def __init__(self):
        self.grafo_actual = None
        self.historial = []
    
    def crear_grafo(self, dirigido=False):
        """Crear un nuevo grafo"""
        if dirigido:
            self.grafo_actual = Digrafo()
        else:
            self.grafo_actual = Grafo()
        return self.grafo_actual
    
    def agregar_vertice(self, etiqueta=None, datos=None):
        """Agregar vértice al grafo actual"""
        if self.grafo_actual:
            return self.grafo_actual.agregar_vertice(etiqueta, datos)
        return None
    
    def agregar_arista(self, origen, destino, peso=1):
        """Agregar arista al grafo actual"""
        if self.grafo_actual:
            return self.grafo_actual.agregar_arista(origen, destino, peso)
        return False
    
    def ejecutar_algoritmo(self, algoritmo, **kwargs):
        """Ejecutar algoritmo sobre el grafo actual"""
        if not self.grafo_actual:
            return None
        
        if algoritmo == 'bfs':
            return AlgoritmosGrafos.bfs(self.grafo_actual, kwargs.get('inicio'))
        elif algoritmo == 'dfs':
            return AlgoritmosGrafos.dfs(self.grafo_actual, kwargs.get('inicio'))
        elif algoritmo == 'dijkstra':
            return AlgoritmosGrafos.dijkstra(self.grafo_actual, kwargs.get('inicio'))
        
        return None
    
    def obtener_info_grafo(self):
        """Obtener información del grafo actual"""
        if not self.grafo_actual:
            return "No hay grafo activo"
        
        info = f"Tipo: {'Digrafo' if self.grafo_actual.dirigido else 'Grafo'}\n"
        info += f"Vértices: {len(self.grafo_actual.vertices)}\n"
        info += f"Aristas: {len(self.grafo_actual.aristas)}"
        
        return info