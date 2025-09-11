import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

class Visualizador:
    def __init__(self):
        self.fig, self.ax = plt.subplots(figsize=(12, 8))
        self.posiciones = {}
    
    def dibujar_grafo(self, grafo, layout='spring'):
        G = nx.DiGraph() if grafo.dirigido else nx.Graph()
        
        # Agregar vértices con etiquetas
        for vertice in grafo.obtener_vertices():
            G.add_node(vertice.id, label=vertice.etiqueta, datos=vertice.datos)
        
        # Agregar aristas con pesos
        for arista in grafo.obtener_aristas():
            G.add_edge(arista.origen, arista.destino, weight=arista.peso)
        
        # Calcular layout
        if layout == 'spring':
            self.posiciones = nx.spring_layout(G, k=2, iterations=50)
        elif layout == 'circular':
            self.posiciones = nx.circular_layout(G)
        elif layout == 'random':
            self.posiciones = nx.random_layout(G)
        else:
            self.posiciones = nx.spring_layout(G)
        
        # Limpiar axis antes de dibujar
        self.ax.clear()
        
        # Dibujar nodos
        nx.draw_networkx_nodes(G, self.posiciones, ax=self.ax, 
                              node_size=800, node_color='lightblue',
                              edgecolors='black', linewidths=2)
        
        # Dibujar aristas
        if grafo.dirigido:
            nx.draw_networkx_edges(G, self.posiciones, ax=self.ax,
                                  arrowstyle='->', arrowsize=20,
                                  edge_color='gray', width=2)
        else:
            nx.draw_networkx_edges(G, self.posiciones, ax=self.ax,
                                  edge_color='gray', width=2)
        
        # Dibujar etiquetas de nodos
        labels = {n: G.nodes[n]['label'] for n in G.nodes()}
        nx.draw_networkx_labels(G, self.posiciones, ax=self.ax, 
                               labels=labels, font_size=10, font_weight='bold')
        
        # Dibujar pesos de aristas
        edge_labels = {(u, v): f"{d['weight']}" for u, v, d in G.edges(data=True)}
        nx.draw_networkx_edge_labels(G, self.posiciones, ax=self.ax,
                                    edge_labels=edge_labels, font_size=8)
        
        titulo = "Digrafo" if grafo.dirigido else "Grafo"
        self.ax.set_title(f"{titulo} - {len(G.nodes())} nodos, {len(G.edges())} aristas",
                         fontsize=14, fontweight='bold')
        self.ax.set_axis_off()
        
        # Ajustar márgenes
        plt.tight_layout()
    
    def mostrar(self):
        """Mostrar la visualización"""
        plt.show()
    
    def guardar_imagen(self, filename='grafo.png'):
        """Guardar la visualización como imagen"""
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Imagen guardada como {filename}")