import re
from typing import List, Dict, Tuple, Optional

class Patrones:
    """Patrones regex para detectar elementos de grafos en enunciados"""
    
    @staticmethod
    def detectar_vertices(enunciado: str) -> List[Tuple[str, str]]:
        """
        Detecta vértices en el enunciado
        Retorna: [(id_detectado, etiqueta)]
        """
        vertices = []
        
        # Patrones para detectar vértices
        patrones = [
            r'(?:vértice|nodo|punto)\s+([A-Za-z0-9]+)(?:\s+llamado\s+([A-Za-z0-9_]+))?',
            r'([A-Za-z0-9]+)(?:\s+es\s+un\s+(?:vértice|nodo))',
            r'crear\s+(?:vértice|nodo)\s+([A-Za-z0-9]+)',
            r'([A-Za-z0-9]+)(?:\s+→|\s+--|\s+conecta\s+a|\s+va\s+a)',
            r'\b([A-Z])\b(?=\s*(?:→|--|conecta|va|peso))'
        ]
        
        for patron in patrones:
            matches = re.finditer(patron, enunciado, re.IGNORECASE)
            for match in matches:
                if match.group(1):
                    vertice_id = match.group(1)
                    etiqueta = match.group(2) if match.groups() > 1 and match.group(2) else vertice_id
                    vertices.append((vertice_id, etiqueta))
        
        return list(set(vertices))  # Eliminar duplicados
    
    @staticmethod
    def detectar_aristas(enunciado: str) -> List[Tuple[str, str, Optional[float], bool]]:
        """
        Detecta aristas en el enunciado
        Retorna: [(origen, destino, peso, dirigida)]
        """
        aristas = []
        
        # Patrones para aristas
        patrones = [
            # Formato: A → B (peso X)
            r'([A-Za-z0-9]+)\s*→\s*([A-Za-z0-9]+)(?:\s*\(?peso\s*[:=]?\s*([0-9.]+)\)?)?',
            # Formato: A -- B (peso X)
            r'([A-Za-z0-9]+)\s*--\s*([A-Za-z0-9]+)(?:\s*\(?peso\s*[:=]?\s*([0-9.]+)\)?)?',
            # Formato: A conecta a B con peso X
            r'([A-Za-z0-9]+)\s+conecta\s+(?:a|con)\s+([A-Za-z0-9]+)(?:\s+con\s+peso\s+([0-9.]+))?',
            # Formato: De A a B con distancia X
            r'(?:de|desde)\s+([A-Za-z0-9]+)\s+a\s+([A-Za-z0-9]+)(?:\s+con\s+(?:distancia|peso)\s+([0-9.]+))?',
            # Formato: A va a B (X km)
            r'([A-Za-z0-9]+)\s+va\s+a\s+([A-Za-z0-9]+)(?:\s*\(([0-9.]+)\s*(?:km|unidades)?\))?'
        ]
        
        for patron in patrones:
            matches = re.finditer(patron, enunciado, re.IGNORECASE)
            for match in matches:
                if match.group(1) and match.group(2):
                    origen = match.group(1)
                    destino = match.group(2)
                    peso = float(match.group(3)) if match.group(3) else 1.0
                    
                    # Determinar si es dirigida por el tipo de flecha
                    dirigida = '→' in match.group(0) or 'va a' in match.group(0).lower() or 'conecta a' in match.group(0).lower()
                    
                    aristas.append((origen, destino, peso, dirigida))
        
        return aristas
    
    @staticmethod
    def detectar_tipo_grafo(enunciado: str) -> bool:
        """
        Detecta si el grafo es dirigido basado en el enunciado
        Retorna: True si es dirigido, False si no dirigido
        """
        dirigido_palabras = ['dirigido', 'directo', 'directional', 'dirección', '→', '->', 'va a', 'conecta a']
        no_dirigido_palabras = ['no dirigido', 'bidireccional', 'undirected', '--', '<->', 'conecta con']
        
        enunciado_lower = enunciado.lower()
        
        for palabra in dirigido_palabras:
            if palabra in enunciado_lower:
                return True
        
        for palabra in no_dirigido_palabras:
            if palabra in enunciado_lower:
                return False
        
        # Por defecto, si hay flechas → es dirigido, si hay -- es no dirigido
        if '→' in enunciado or '->' in enunciado:
            return True
        elif '--' in enunciado or '<->' in enunciado:
            return False
        
        return False  # Por defecto no dirigido
    
    @staticmethod
    def extraer_nombre_grafo(enunciado: str) -> str:
        """
        Extrae el nombre del grafo del enunciado
        """
        patrones = [
            r'grafo\s+(?:llamado|denominado|nombre)\s+["\']?([A-Za-z0-9_\s]+)["\']?',
            r'crear\s+(?:un\s+)?(?:grafo|digrafo)\s+(?:llamado|denominado|nombre)\s+["\']?([A-Za-z0-9_\s]+)["\']?',
            r'["\']([A-Za-z0-9_\s]+)["\']\s+es\s+un\s+(?:grafo|digrafo)'
        ]
        
        for patron in patrones:
            match = re.search(patron, enunciado, re.IGNORECASE)
            if match and match.group(1):
                return match.group(1).strip()
        
        return "Grafo_" + str(hash(enunciado) % 1000)