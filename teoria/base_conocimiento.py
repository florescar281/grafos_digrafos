class BaseConocimiento:
    """Base de conocimiento sobre teoría de grafos"""
    
    CONOCIMIENTO = {
        # Conceptos básicos
        "grafo": {
            "definicion": "Un grafo G = (V, E) es una estructura matemática compuesta por:\n"
                         "- V: conjunto de vértices (nodos)\n"
                         "- E: conjunto de aristas (conexiones entre vértices)",
            "ejemplos": ["Grafo social: personas conectadas por amistades",
                        "Grafo de red: computadoras conectadas por cables",
                        "Grafo de transporte: ciudades conectadas por carreteras"],
            "tipos": ["Grafo no dirigido", "Grafo dirigido (digrafo)", "Grafo ponderado", 
                     "Grafo simple", "Multigrafo", "Grafo completo", "Grafo bipartito"]
        },
        
        "digrafo": {
            "definicion": "Grafo dirigido (digrafo) donde las aristas tienen dirección.\n"
                         "Las aristas se representan como pares ordenados (u, v) donde\n"
                         "u es el vértice origen y v es el vértice destino.",
            "caracteristicas": ["Las aristas son flechas con dirección",
                               "Puede tener bucles (aristas de un vértice a sí mismo)",
                               "El grado de entrada y salida pueden ser diferentes"],
            "aplicaciones": ["Redes de flujo", "Dependencias entre tareas", 
                           "Redes sociales dirigidas (seguidores)"]
        },
        
        # Algoritmos
        "bfs": {
            "definicion": "Búsqueda en Amplitud (Breadth-First Search)\n"
                         "Algoritmo que explora todos los vértices del mismo nivel antes de pasar al siguiente.",
            "pasos": ["1. Comenzar desde un vértice origen",
                     "2. Visitar todos los vecinos directos",
                     "3. Luego visitar los vecinos de los vecinos, y así sucesivamente"],
            "complejidad": "O(V + E) donde V es número de vértices y E número de aristas",
            "aplicaciones": ["Encontrar el camino más corto en grafos no ponderados",
                           "Verificar conectividad", "Recorrido nivel por nivel"]
        },
        
        "dfs": {
            "definicion": "Búsqueda en Profundidad (Depth-First Search)\n"
                         "Algoritmo que explora lo más profundo posible por cada rama antes de retroceder.",
            "pasos": ["1. Comenzar desde un vértice origen",
                     "2. Visitar un vecino no visitado",
                     "3. Repetir recursivamente hasta llegar a un vértice sin vecinos no visitados",
                     "4. Retroceder (backtrack) y continuar"],
            "complejidad": "O(V + E)",
            "aplicaciones": ["Detectar ciclos", "Ordenamiento topológico", 
                           "Componentes conexas", "Laberintos"]
        },
        
        "dijkstra": {
            "definicion": "Algoritmo de Dijkstra para encontrar el camino más corto\n"
                         "desde un vértice origen a todos los demás vértices en grafos con pesos no negativos.",
            "pasos": ["1. Inicializar distancias: 0 para el origen, ∞ para los demás",
                     "2. Usar una cola de prioridad para procesar vértices",
                     "3. Para cada vértice, relajar las aristas a sus vecinos",
                     "4. Actualizar distancias si se encuentra un camino más corto"],
            "complejidad": "O((V + E) log V) con cola de prioridad",
            "requisitos": ["Pesos no negativos", "Grafo conexo (para alcanzar todos los vértices)"]
        },
        
        # Propiedades
        "grado": {
            "definicion": "El grado de un vértice es el número de aristas incidentes a él.\n"
                         "En grafos dirigidos: grado de entrada + grado de salida.",
            "formula": "Para grafo no dirigido: grado(v) = número de aristas incidentes\n"
                      "Para digrafo: grado_entrada(v) + grado_salida(v)",
            "tipos": ["Grado mínimo", "Grado máximo", "Grado promedio"]
        },
        
        "camino": {
            "definicion": "Secuencia de vértices donde cada par consecutivo está conectado por una arista.",
            "tipos": ["Camino simple: sin vértices repetidos",
                     "Camino elemental: sin aristas repetidas",
                     "Camino Euleriano: usa cada arista exactamente una vez",
                     "Camino Hamiltoniano: visita cada vértice exactamente una vez"]
        },
        
        "ciclo": {
            "definicion": "Camino que comienza y termina en el mismo vértice sin aristas repetidas.",
            "tipos": ["Ciclo simple: sin vértices repetidos (excepto inicio/fin)",
                     "Ciclo Euleriano: ciclo que usa cada arista exactamente una vez",
                     "Ciclo Hamiltoniano: ciclo que visita cada vértice exactamente una vez"]
        },
        
        # Tipos especiales
        "arbol": {
            "definicion": "Grafo conexo sin ciclos. Equivalentemente:\n"
                         "- Grafo conexo con n vértices y n-1 aristas\n"
                         "- Grafo sin ciclos y conexo",
            "propiedades": ["Exactamente un camino entre cualquier par de vértices",
                           "Mínimo número de aristas para conectar todos los vértices",
                           "Estructura jerárquica natural"]
        },
        
        "grafo completo": {
            "definicion": "Grafo donde cada par de vértices distintos está conectado por una arista.",
            "propiedades": [f"Número de aristas: n(n-1)/2 para K_n (grafo completo con n vértices)",
                           "Grado de cada vértice: n-1",
                           "Altamente conectado pero costoso en términos de aristas"]
        },
        
        "grafo bipartito": {
            "definicion": "Grafo cuyos vértices pueden dividirse en dos conjuntos disjuntos\n"
                         "tal que todas las aristas conectan vértices de diferentes conjuntos.",
            "caracteristicas": ["No contiene ciclos de longitud impar",
                               "Puede ser completo (K_{m,n})"],
            "aplicaciones": ["Problemas de asignación", "Emparejamiento", "Redes sociales"]
        }
    }
    
    @classmethod
    def obtener_informacion(cls, concepto: str) -> dict:
        """Obtiene información sobre un concepto de teoría de grafos"""
        concepto = concepto.lower().strip()
        return cls.CONOCIMIENTO.get(concepto, {"error": f"Concepto '{concepto}' no encontrado"})
    
    @classmethod
    def listar_conceptos(cls) -> list:
        """Lista todos los conceptos disponibles"""
        return list(cls.CONOCIMIENTO.keys())
    
    @classmethod
    def buscar_conceptos(cls, palabra_clave: str) -> list:
        """Busca conceptos que contengan una palabra clave"""
        palabra_clave = palabra_clave.lower()
        return [concepto for concepto in cls.CONOCIMIENTO 
                if palabra_clave in concepto or 
                any(palabra_clave in str(valor).lower() 
                   for valor in cls.CONOCIMIENTO[concepto].values())]