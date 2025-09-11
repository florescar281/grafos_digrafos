#!/usr/bin/env python3
"""
Programa principal con procesamiento de enunciados y teoría de grafos
"""

from grafo.grafo import Grafo
from grafo.digrafo import Digrafo
from interfaz.visualizador import Visualizador
from grafo.algoritmos import AlgoritmosGrafos
from procesamiento.procesador_enunciados import ProcesadorEnunciados, EJEMPLOS_ENUNCIADOS
from teoria.respondedor import RespondedorTeoria  

def modo_teoria():
    """Modo de consulta teórica"""
    respondedor = RespondedorTeoria()
    respondedor.modo_interactivo()

def procesar_enunciado_usuario():
    """Procesa un enunciado ingresado por el usuario"""
    procesador = ProcesadorEnunciados()
    
    print("💬 Ingresa un enunciado para crear el grafo:")
    print("Ejemplos:")
    for i, ejemplo in enumerate(EJEMPLOS_ENUNCIADOS[:2], 1):
        print(f"  {i}. {ejemplo}")
    print()
    
    while True:
        enunciado = input("Tu enunciado (o 'salir' para terminar): ").strip()
        
        if enunciado.lower() in ['salir', 'exit', 'quit']:
            break
        
        if not enunciado:
            continue
        
        try:
            # Procesar enunciado
            grafo = procesador.procesar_enunciado(enunciado)
            
            # Visualizar
            if grafo.vertices:
                vis = Visualizador()
                layout = 'spring' if len(grafo.vertices) > 5 else 'circular'
                vis.dibujar_grafo(grafo, layout=layout)
                vis.mostrar()
                
                # Mostrar información adicional
                print("\n📊 Información del grafo:")
                print(f"   Tipo: {'Digrafo' if grafo.dirigido else 'Grafo'}")
                print(f"   Vértices: {len(grafo.vertices)}")
                print(f"   Aristas: {len(grafo.aristas)}")
                
                # Ejecutar BFS si hay vértices
                if grafo.vertices:
                    primer_vertice = list(grafo.vertices.keys())[0]
                    print(f"   BFS desde {primer_vertice}: {AlgoritmosGrafos.bfs(grafo, primer_vertice)}")
            else:
                print("❌ No se pudieron detectar vértices en el enunciado")
                
        except Exception as e:
            print(f"❌ Error procesando el enunciado: {e}")
        
        print("\n" + "="*60)

def main():
    """Función principal"""
    print("=" * 60)
    print("           🎯 SISTEMA INTEGRAL DE GRAFOS")
    print("=" * 60)
    print("Procesamiento de enunciados + Teoría de grafos offline")
    print()
    
    while True:
        print("\nOpciones:")
        print("1. 💬 Procesar enunciado (crear grafo)")
        print("2. 📚 Modo teoría (consultas offline)")
        print("3. 🧪 Ver ejemplos automáticos")
        print("4. 🚪 Salir")
        
        opcion = input("Selecciona una opción (1-4): ").strip()
        
        if opcion == '1':
            procesar_enunciado_usuario()
        elif opcion == '2':
            modo_teoria()
        elif opcion == '3':
            print("\n📖 EJEMPLOS DE ENUNCIADOS VÁLIDOS:")
            for i, ejemplo in enumerate(EJEMPLOS_ENUNCIADOS, 1):
                print(f"{i}. {ejemplo}")
            pass
        elif opcion == '4':
            print("¡Hasta luego! 👋")
            break
        else:
            print("❌ Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()