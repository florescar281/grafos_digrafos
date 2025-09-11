import re
from typing import Dict, List, Optional
from .base_conocimiento import BaseConocimiento
from .glosario import GlosarioGrafos

class RespondedorTeoria:
    """Motor de respuestas para consultas teóricas sobre grafos"""
    
    PATRONES_PREGUNTAS = [
        (r'(?:qué|que)\s+es\s+(\w+)', 'definicion'),
        (r'defin[ie]\s+(\w+)', 'definicion'),
        (r'expli[qc]\s+(\w+)', 'definicion'),
        (r'caracter[íi]sticas\s+de\s+(\w+)', 'caracteristicas'),
        (r'propiedades\s+de\s+(\w+)', 'caracteristicas'),
        (r'aplicaciones\s+de\s+(\w+)', 'aplicaciones'),
        (r'para\s+que\s+sirve\s+(\w+)', 'aplicaciones'),
        (r'usos\s+de\s+(\w+)', 'aplicaciones'),
        (r'complejidad\s+de\s+(\w+)', 'complejidad'),
        (r'c[óo]mo\s+funciona\s+(\w+)', 'pasos'),
        (r'pasos\s+de\s+(\w+)', 'pasos'),
        (r'algoritmo\s+(\w+)', 'definicion'),
        (r'(\w+)\s+en\s+grafos', 'definicion'),
        (r'define\s+(\w+)', 'definicion'),
        (r'qu[ée]\s+es\s+un\s+(\w+)', 'definicion'),
        (r'qu[ée]\s+son\s+los\s+(\w+)', 'definicion'),
        (r'list[ae]\s+conceptos', 'listar_conceptos'),
        (r'conceptos\s+de\s+grafos', 'listar_conceptos'),
        (r'buscar\s+(\w+)', 'buscar'),
        (r'glosario\s+(\w+)', 'glosario'),
        (r'defin[ie]\s+el\s+t[ée]rmino\s+(\w+)', 'glosario'),
        (r'qu[ée]\s+significa\s+(\w+)', 'glosario')
    ]
    
    def __init__(self):
        self.base = BaseConocimiento
        self.glosario = GlosarioGrafos
    
    def responder_pregunta(self, pregunta: str) -> str:
        """Responde una pregunta sobre teoría de grafos"""
        pregunta = pregunta.lower().strip()
        
        # Verificar si es saludo
        if any(saludo in pregunta for saludo in ['hola', 'hi', 'hello', 'buenos']):
            return "¡Hola! Soy tu asistente de teoría de grafos. ¿En qué puedo ayudarte?"
        
        # Verificar si es despedida
        if any(despedida in pregunta for despedida in ['adiós', 'bye', 'chao', 'gracias']):
            return "¡Hasta luego! Espero haberte ayudado con la teoría de grafos."
        
        # Buscar patrón que coincida
        for patron, tipo_respuesta in self.PATRONES_PREGUNTAS:
            match = re.search(patron, pregunta, re.IGNORECASE)
            if match:
                concepto = match.group(1)
                return self._generar_respuesta(concepto, tipo_respuesta)
        
        # Si no coincide ningún patrón
        return self._respuesta_por_defecto(pregunta)
    
    def _generar_respuesta(self, concepto: str, tipo: str) -> str:
        """Genera respuesta basada en el tipo solicitado"""
        if tipo == 'listar_conceptos':
            conceptos = self.base.listar_conceptos()
            return "📚 Conceptos disponibles:\n" + "\n".join(f"• {c}" for c in sorted(conceptos))
        
        if tipo == 'buscar':
            resultados = self.base.buscar_conceptos(concepto)
            if resultados:
                return f"🔍 Resultados para '{concepto}':\n" + "\n".join(f"• {r}" for r in resultados)
            else:
                return f"❌ No encontré conceptos relacionados con '{concepto}'"
        
        if tipo == 'glosario':
            definicion = self.glosario.definir_termino(concepto)
            return f"📖 {concepto.upper()}: {definicion}"
        
        # Para otros tipos, obtener información del concepto
        info = self.base.obtener_informacion(concepto)
        
        if "error" in info:
            # Intentar búsqueda en glosario
            definicion_glosario = self.glosario.definir_termino(concepto)
            if "no encontrado" not in definicion_glosario:
                return f"📖 {concepto.upper()}: {definicion_glosario}"
            return info["error"]
        
        if tipo == 'definicion':
            respuesta = f"📚 {concepto.upper()}\n{info.get('definicion', 'Definición no disponible')}"
            if 'ejemplos' in info:
                respuesta += "\n\n📋 Ejemplos:\n" + "\n".join(f"• {e}" for e in info['ejemplos'])
            return respuesta
        
        elif tipo == 'caracteristicas':
            if 'caracteristicas' in info:
                return f"🌟 Características de {concepto}:\n" + "\n".join(f"• {c}" for c in info['caracteristicas'])
            elif 'propiedades' in info:
                return f"🌟 Propiedades de {concepto}:\n" + "\n".join(f"• {p}" for p in info['propiedades'])
            else:
                return f"ℹ️ No hay características específicas para {concepto}"
        
        elif tipo == 'aplicaciones':
            if 'aplicaciones' in info:
                return f"🚀 Aplicaciones de {concepto}:\n" + "\n".join(f"• {a}" for a in info['aplicaciones'])
            else:
                return f"ℹ️ No hay aplicaciones específicas documentadas para {concepto}"
        
        elif tipo == 'complejidad':
            if 'complejidad' in info:
                return f"⏱️ Complejidad de {concepto}: {info['complejidad']}"
            else:
                return f"ℹ️ No hay información de complejidad para {concepto}"
        
        elif tipo == 'pasos':
            if 'pasos' in info:
                return f"🔧 Pasos de {concepto}:\n" + "\n".join(f"{paso}" for paso in info['pasos'])
            else:
                return f"ℹ️ No hay pasos documentados para {concepto}"
        
        return f"❌ No pudo generar respuesta para {concepto}"
    
    def _respuesta_por_defecto(self, pregunta: str) -> str:
        """Respuesta cuando no se reconoce el patrón"""
        sugerencias = [
            "Puedes preguntar sobre: 'qué es un grafo', 'definición de árbol', 'aplicaciones de bfs'",
            "Intenta con: 'complejidad de dijkstra', 'características de digrafo'",
            "O pide: 'lista de conceptos', 'buscar camino', 'glosario vértice'"
        ]
        
        return (
            "🤔 No estoy seguro de cómo responder eso.\n\n"
            "💡 " + "\n💡 ".join(sugerencias) +
            "\n\n¿En qué otro aspecto de la teoría de grafos puedo ayudarte?"
        )
    
    def modo_interactivo(self):
        """Modo de conversación interactiva"""
        print("💬 Modo Teoría de Grafos - Escribe 'salir' para terminar")
        print("💡 Ejemplo: 'qué es un grafo', 'explica bfs', 'complejidad de dijkstra'")
        print("-" * 50)
        
        while True:
            try:
                pregunta = input("\nTú: ").strip()
                if pregunta.lower() in ['salir', 'exit', 'quit']:
                    print("👋 ¡Hasta luego!")
                    break
                
                if pregunta:
                    respuesta = self.responder_pregunta(pregunta)
                    print(f"\n🤖 {respuesta}")
                    
            except KeyboardInterrupt:
                print("\n👋 ¡Hasta luego!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")