class GlosarioGrafos:
    """Diccionario de términos de teoría de grafos"""
    
    TERMINOS = {
        "vértice": "También llamado nodo. Elemento fundamental del grafo.",
        "nodo": "Sinónimo de vértice. Punto de conexión en el grafo.",
        "arista": "Conexión entre dos vértices. También llamada arco o edge.",
        "peso": "Valor numérico asignado a una arista que representa costo, distancia, etc.",
        "adyacente": "Vértices conectados por una arista son adyacentes.",
        "incidente": "Arista que conecta a un vértice es incidente a ese vértice.",
        "grado": "Número de aristas incidentes a un vértice.",
        "camino": "Secuencia de vértices conectados por aristas.",
        "ciclo": "Camino que comienza y termina en el mismo vértice.",
        "conexo": "Grafo donde existe un camino entre cualquier par de vértices.",
        "componente conexa": "Subgrafo conexo maximal.",
        "árbol": "Grafo conexo sin ciclos.",
        "bosque": "Conjunto de árboles (grafo acíclico).",
        "grafo completo": "Grafo donde todo par de vértices está conectado.",
        "grafo bipartito": "Grafo cuyos vértices se dividen en dos conjuntos disjuntos.",
        "matriz de adyacencia": "Representación del grafo usando una matriz.",
        "lista de adyacencia": "Representación del grafo usando listas de vecinos.",
        "isomorfismo": "Correspondencia biyectiva que preserva las adyacencias.",
        "planar": "Grafo que puede dibujarse en el plano sin que se crucen aristas.",
        "euleriano": "Grafo que contiene un ciclo Euleriano.",
        "hamiltoniano": "Grafo que contiene un ciclo Hamiltoniano.",
        "coloración": "Asignación de colores a vértices tal que vértices adyacentes tengan colores diferentes.",
        "clique": "Subgrafo completo maximal.",
        "cubierta": "Conjunto de vértices que toca todas las aristas.",
        "emparejamiento": "Conjunto de aristas sin vértices en común."
    }
    
    @classmethod
    def definir_termino(cls, termino: str) -> str:
        """Obtiene la definición de un término"""
        termino = termino.lower().strip()
        return cls.TERMINOS.get(termino, f"Término '{termino}' no encontrado en el glosario.")
    
    @classmethod
    def buscar_terminos(cls, palabra_clave: str) -> dict:
        """Busca términos que contengan una palabra clave"""
        palabra_clave = palabra_clave.lower()
        resultados = {}
        for termino, definicion in cls.TERMINOS.items():
            if palabra_clave in termino or palabra_clave in definicion.lower():
                resultados[termino] = definicion
        return resultados
    
    @classmethod
    def listar_terminos(cls) -> list:
        """Lista todos los términos del glosario"""
        return list(cls.TERMINOS.keys())