from collections import deque
import heapq

class AlgoritmosGrafos:
    @staticmethod
    def bfs(grafo, inicio):
        """Búsqueda en amplitud"""
        visitados = set()
        cola = deque([inicio])
        resultado = []
        
        while cola:
            vertice_id = cola.popleft()
            if vertice_id not in visitados:
                visitados.add(vertice_id)
                resultado.append(vertice_id)
                
                for vecino, _ in grafo.obtener_vecinos(vertice_id):
                    if vecino not in visitados:
                        cola.append(vecino)
        
        return resultado
    
    @staticmethod
    def dfs(grafo, inicio):
        """Búsqueda en profundidad"""
        visitados = set()
        resultado = []
        
        def _dfs(vertice_id):
            if vertice_id not in visitados:
                visitados.add(vertice_id)
                resultado.append(vertice_id)
                
                for vecino, _ in grafo.obtener_vecinos(vertice_id):
                    _dfs(vecino)
        
        _dfs(inicio)
        return resultado
    
    @staticmethod
    def dijkstra(grafo, inicio):
        """Algoritmo de Dijkstra para caminos mínimos"""
        distancias = {v: float('inf') for v in grafo.vertices}
        distancias[inicio] = 0
        cola_prioridad = [(0, inicio)]
        
        while cola_prioridad:
            dist_actual, vertice_actual = heapq.heappop(cola_prioridad)
            
            if dist_actual > distancias[vertice_actual]:
                continue
            
            for vecino, peso in grafo.obtener_vecinos(vertice_actual):
                distancia = dist_actual + peso
                
                if distancia < distancias[vecino]:
                    distancias[vecino] = distancia
                    heapq.heappush(cola_prioridad, (distancia, vecino))
        
        return distancias