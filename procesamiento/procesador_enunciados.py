from typing import Dict, List, Optional, Tuple
import re
from grafo.grafo import Grafo
from grafo.digrafo import Digrafo
from .patrones import Patrones

class ProcesadorEnunciados:
    """Procesa enunciados naturales y construye grafos automáticamente"""
    
    def __init__(self):
        self.patrones = Patrones()
        self.mapeo_vertices: Dict[str, int] = {}  # mapeo id_texto → id_interno
    
    def procesar_enunciado(self, enunciado: str) -> Grafo:
        """
        Procesa un enunciado y crea el grafo correspondiente
        """
        print(f"Procesando enunciado: {enunciado}")
        
        # Determinar tipo de grafo
        es_dirigido = self.patrones.detectar_tipo_grafo(enunciado)
        
        # Crear grafo
        if es_dirigido:
            grafo = Digrafo()
            print("→ Grafo dirigido detectado")
        else:
            grafo = Grafo()
            print("→ Grafo no dirigido detectado")
        
        # Detectar y crear vértices
        vertices_detectados = self.patrones.detectar_vertices(enunciado)
        self._crear_vertices(grafo, vertices_detectados)
        
        # Detectar y crear aristas
        aristas_detectadas = self.patrones.detectar_aristas(enunciado)
        self._crear_aristas(grafo, aristas_detectadas)
        
        # Información del grafo creado
        print(f"✓ Grafo creado: {len(grafo.vertices)} vértices, {len(grafo.aristas)} aristas")
        
        return grafo
    
    def _crear_vertices(self, grafo: Grafo, vertices_detectados: List[Tuple[str, str]]):
        """Crea vértices a partir de los detectados"""
        for vertice_id, etiqueta in vertices_detectados:
            if vertice_id not in self.mapeo_vertices:
                id_interno = grafo.agregar_vertice(etiqueta=etiqueta)
                self.mapeo_vertices[vertice_id] = id_interno
                print(f"✓ Vértice creado: {vertice_id} → {etiqueta} (ID: {id_interno})")
    
    def _crear_aristas(self, grafo: Grafo, aristas_detectadas: List[Tuple[str, str, float, bool]]):
        """Crea aristas a partir de las detectadas"""
        for origen, destino, peso, dirigida in aristas_detectadas:
            if origen in self.mapeo_vertices and destino in self.mapeo_vertices:
                id_origen = self.mapeo_vertices[origen]
                id_destino = self.mapeo_vertices[destino]
                
                # Verificar consistencia de direccionalidad
                if grafo.dirigido != dirigida:
                    print(f"⚠ Advertencia: Arista {origen}→{destino} tiene direccionalidad inconsistente")
                
                try:
                    grafo.agregar_arista(id_origen, id_destino, peso)
                    flecha = "→" if dirigida else "--"
                    print(f"✓ Arista creada: {origen} {flecha} {destino} (peso: {peso})")
                except ValueError as e:
                    print(f"✗ Error creando arista: {e}")
            else:
                print(f"✗ Vértices no encontrados para arista: {origen} → {destino}")
    
    def limpiar_mapeo(self):
        """Limpia el mapeo de vértices para un nuevo procesamiento"""
        self.mapeo_vertices.clear()
    
    def procesar_multiples_enunciados(self, enunciados: List[str]) -> List[Grafo]:
        """Procesa múltiples enunciados y retorna lista de grafos"""
        grafos = []
        for i, enunciado in enumerate(enunciados):
            print(f"\n{'='*50}")
            print(f"PROCESANDO ENUNCIADO {i+1}:")
            print(f"{'='*50}")
            
            self.limpiar_mapeo()
            grafo = self.procesar_enunciado(enunciado)
            grafos.append(grafo)
        
        return grafos

# Ejemplos de uso
EJEMPLOS_ENUNCIADOS = [
    "Crear un grafo con vértices A, B, C, D. A conecta con B peso 5, B conecta con C peso 3, C conecta con D peso 2, D conecta con A peso 4.",
    "Grafo dirigido con nodos Inicio, A, B, Fin. Inicio → A peso 10, Inicio → B peso 5, A → Fin peso 1, B → A peso 3, B → Fin peso 8.",
    "Sistema de ciudades: Madrid, Barcelona, Valencia, Sevilla. Madrid -- Barcelona (600 km), Madrid -- Valencia (350 km), Barcelona -- Valencia (300 km), Sevilla -- Madrid (500 km).",
    "Red de tareas: T1 → T2 peso 2, T2 → T3 peso 4, T1 → T3 peso 5, T3 → T4 peso 3."
]