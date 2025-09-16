import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Importar nuestros módulos existentes
from interfaz.controlador import ControladorGrafo
from interfaz.visualizador import Visualizador
from procesamiento.procesador_enunciados import ProcesadorEnunciados
from teoria.respondedor import RespondedorTeoria

# Estilos básicos
COLOR_FONDO = "#ecf0f1"
COLOR_PRIMARIO = "#2c3e50"
COLOR_ACENTO = "#3498db"
COLOR_TEXTO = "#2c3e50"
COLOR_TEXTO_CLARO = "#ffffff"

FUENTE_TITULO = ("Arial", 16, "bold")
FUENTE_NORMAL = ("Arial", 10)
FUENTE_MONOSPACE = ("Courier New", 9)

class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Grafos y Digrafos")
        self.root.geometry("1200x800")
        self.root.configure(bg=COLOR_FONDO)
        
        # Usar el controlador existente
        self.controlador = ControladorGrafo()
        self.procesador = ProcesadorEnunciados()
        self.respondedor = RespondedorTeoria()
        self.visualizador = None
        
        # Configurar la interfaz
        self._configurar_interfaz()
        
    def _configurar_interfaz(self):
        # Crear notebook (pestañas)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Pestaña 1: Creación de Grafos
        self.frame_creacion = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_creacion, text="🔄 Crear Grafo")
        
        # Pestaña 2: Teoría
        self.frame_teoria = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_teoria, text="📚 Teoría")
        
        # Pestaña 3: Visualización
        self.frame_visualizacion = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_visualizacion, text="📊 Visualización")
        
        # Configurar cada pestaña
        self._configurar_pestaña_creacion()
        self._configurar_pestaña_teoria()
        self._configurar_pestaña_visualizacion()
        
    def _configurar_pestaña_creacion(self):
        # Frame principal
        main_frame = ttk.Frame(self.frame_creacion)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        lbl_titulo = tk.Label(main_frame, bg=COLOR_FONDO, fg=COLOR_PRIMARIO,
                             font=FUENTE_TITULO, text="Crear Grafo desde Enunciado")
        lbl_titulo.pack(pady=10)
        
        # Área de texto para enunciado
        lbl_instrucciones = tk.Label(main_frame, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                                    font=FUENTE_NORMAL,
                                    text="Escribe un enunciado para crear el grafo:")
        lbl_instrucciones.pack(pady=5)
        
        self.texto_enunciado = scrolledtext.ScrolledText(
            main_frame, 
            bg="white", fg=COLOR_TEXTO, font=FUENTE_NORMAL,
            height=8, width=80, relief="sunken", bd=1
        )
        self.texto_enunciado.pack(pady=10, fill='x')
        
        # Ejemplos rápidos
        frame_ejemplos = ttk.Frame(main_frame)
        frame_ejemplos.pack(pady=10, fill='x')
        
        lbl_ejemplos = tk.Label(frame_ejemplos, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                               font=FUENTE_NORMAL, text="Ejemplos rápidos:")
        lbl_ejemplos.pack(anchor='w')
        
        ejemplos = [
            "Grafo: A, B, C. A -- B peso 5, B -- C peso 3",
            "Digrafo: Inicio → A peso 10, A → Fin peso 5"
        ]
        
        for i, ejemplo in enumerate(ejemplos):
            btn = tk.Button(frame_ejemplos, bg=COLOR_ACENTO, fg=COLOR_TEXTO_CLARO,
                          font=FUENTE_NORMAL, text=f"Ejemplo {i+1}", 
                          command=lambda e=ejemplo: self._cargar_ejemplo(e))
            btn.pack(side='left', padx=5)
        
        # Botones de acción
        frame_botones = ttk.Frame(main_frame)
        frame_botones.pack(pady=20)
        
        btn_procesar = tk.Button(frame_botones, bg=COLOR_ACENTO, fg=COLOR_TEXTO_CLARO,
                               font=FUENTE_NORMAL, text="🔄 Procesar Enunciado", 
                               command=self._procesar_enunciado)
        btn_procesar.pack(side='left', padx=10)
        
        btn_limpiar = tk.Button(frame_botones, bg="#34495e", fg=COLOR_TEXTO_CLARO,
                              font=FUENTE_NORMAL, text="🗑️ Limpiar", 
                              command=self._limpiar_enunciado)
        btn_limpiar.pack(side='left', padx=10)
        
        # Área de información del grafo
        self.frame_info = ttk.LabelFrame(main_frame, text="Información del Grafo")
        self.frame_info.pack(pady=10, fill='x')
        
        self.lbl_info = tk.Label(self.frame_info, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                                font=FUENTE_NORMAL, text="No hay grafo creado")
        self.lbl_info.pack(pady=10)
        
    def _configurar_pestaña_teoria(self):
        main_frame = ttk.Frame(self.frame_teoria)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        lbl_titulo = tk.Label(main_frame, bg=COLOR_FONDO, fg=COLOR_PRIMARIO,
                             font=FUENTE_TITULO, text="Consultas de Teoría de Grafos")
        lbl_titulo.pack(pady=10)
        
        # Entrada de consulta
        lbl_consulta = tk.Label(main_frame, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                               font=FUENTE_NORMAL,
                               text="Haz una pregunta sobre teoría de grafos:")
        lbl_consulta.pack(pady=5)
        
        self.entrada_consulta = tk.Entry(main_frame, bg="white", fg=COLOR_TEXTO,
                                       font=FUENTE_NORMAL, width=60, relief="sunken", bd=1)
        self.entrada_consulta.pack(pady=10)
        self.entrada_consulta.bind('<Return>', lambda e: self._responder_consulta())
        
        # Botón de consulta
        btn_consultar = tk.Button(main_frame, bg=COLOR_ACENTO, fg=COLOR_TEXTO_CLARO,
                                font=FUENTE_NORMAL, text="🤖 Consultar", 
                                command=self._responder_consulta)
        btn_consultar.pack(pady=10)
        
        # Área de respuesta
        lbl_respuesta = tk.Label(main_frame, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                                font=FUENTE_NORMAL, text="Respuesta:")
        lbl_respuesta.pack(pady=5, anchor='w')
        
        self.texto_respuesta = scrolledtext.ScrolledText(
            main_frame, 
            bg="white", fg=COLOR_TEXTO, font=FUENTE_MONOSPACE,
            height=15, width=80, relief="sunken", bd=1, wrap="word"
        )
        self.texto_respuesta.pack(pady=10, fill='both', expand=True)
        self.texto_respuesta.config(state='disabled')
        
        # Ejemplos de consultas
        frame_ejemplos = ttk.Frame(main_frame)
        frame_ejemplos.pack(pady=10, fill='x')
        
        consultas_ejemplo = [
            "¿Qué es un grafo?",
            "Explica BFS",
            "Aplicaciones de árboles"
        ]
        
        for consulta in consultas_ejemplo:
            btn = tk.Button(frame_ejemplos, bg="#34495e", fg=COLOR_TEXTO_CLARO,
                          font=FUENTE_NORMAL, text=consulta[:15] + "...", 
                          command=lambda c=consulta: self._cargar_consulta_ejemplo(c))
            btn.pack(side='left', padx=5)
        
    def _configurar_pestaña_visualizacion(self):
        main_frame = ttk.Frame(self.frame_visualizacion)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        lbl_titulo = tk.Label(main_frame, bg=COLOR_FONDO, fg=COLOR_PRIMARIO,
                             font=FUENTE_TITULO, text="Visualización del Grafo")
        lbl_titulo.pack(pady=10)
        
        # Frame para controles
        frame_controles = ttk.Frame(main_frame)
        frame_controles.pack(pady=10, fill='x')
        
        lbl_layout = tk.Label(frame_controles, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                            font=FUENTE_NORMAL, text="Layout:")
        lbl_layout.pack(side='left', padx=5)
        
        self.combo_layout = ttk.Combobox(frame_controles, 
                                       values=['spring', 'circular', 'random'],
                                       width=15)
        self.combo_layout.pack(side='left', padx=5)
        self.combo_layout.set('spring')
        
        btn_visualizar = tk.Button(frame_controles, bg=COLOR_ACENTO, fg=COLOR_TEXTO_CLARO,
                                 font=FUENTE_NORMAL, text="📊 Visualizar", 
                                 command=self._visualizar_grafo)
        btn_visualizar.pack(side='left', padx=10)
        
        btn_guardar = tk.Button(frame_controles, bg="#34495e", fg=COLOR_TEXTO_CLARO,
                              font=FUENTE_NORMAL, text="💾 Guardar Imagen", 
                              command=self._guardar_imagen)
        btn_guardar.pack(side='left', padx=10)
        
        # Botones de algoritmos
        frame_algoritmos = ttk.Frame(main_frame)
        frame_algoritmos.pack(pady=10, fill='x')
        
        lbl_algoritmos = tk.Label(frame_algoritmos, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                                 font=FUENTE_NORMAL, text="Algoritmos:")
        lbl_algoritmos.pack(side='left', padx=5)
        
        btn_bfs = tk.Button(frame_algoritmos, bg="#27ae60", fg=COLOR_TEXTO_CLARO,
                          font=FUENTE_NORMAL, text="BFS", 
                          command=lambda: self._ejecutar_algoritmo('bfs'))
        btn_bfs.pack(side='left', padx=5)
        
        btn_dfs = tk.Button(frame_algoritmos, bg="#27ae60", fg=COLOR_TEXTO_CLARO,
                          font=FUENTE_NORMAL, text="DFS", 
                          command=lambda: self._ejecutar_algoritmo('dfs'))
        btn_dfs.pack(side='left', padx=5)
        
        btn_dijkstra = tk.Button(frame_algoritmos, bg="#27ae60", fg=COLOR_TEXTO_CLARO,
                               font=FUENTE_NORMAL, text="Dijkstra", 
                               command=lambda: self._ejecutar_algoritmo('dijkstra'))
        btn_dijkstra.pack(side='left', padx=5)
        
        # Área para la visualización
        self.frame_grafico = ttk.Frame(main_frame)
        self.frame_grafico.pack(pady=10, fill='both', expand=True)
        
        # Label inicial
        self.lbl_grafico_vacio = tk.Label(self.frame_grafico, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                                         font=FUENTE_NORMAL,
                                         text="No hay grafo para visualizar.\nCrea un grafo en la pestaña 'Crear Grafo'")
        self.lbl_grafico_vacio.pack(expand=True)
        
        self.canvas = None
        self.figura_actual = None
        
    def _cargar_ejemplo(self, ejemplo):
        """Carga un ejemplo en el área de texto"""
        self.texto_enunciado.delete(1.0, tk.END)
        self.texto_enunciado.insert(1.0, ejemplo)
        
    def _procesar_enunciado(self):
        """Procesa el enunciado y crea el grafo"""
        enunciado = self.texto_enunciado.get(1.0, tk.END).strip()
        
        if not enunciado:
            messagebox.showwarning("Advertencia", "Por favor, escribe un enunciado.")
            return
        
        try:
            # Usar el procesador de enunciados
            grafo = self.procesador.procesar_enunciado(enunciado)
            self.controlador.grafo_actual = grafo
            self._actualizar_info_grafo()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al procesar: {str(e)}")
    
    def _actualizar_info_grafo(self):
        """Actualiza la información del grafo en la interfaz"""
        if self.controlador.grafo_actual:
            grafo = self.controlador.grafo_actual
            info = f"Tipo: {'Digrafo' if grafo.dirigido else 'Grafo'}\n"
            info += f"Vértices: {len(grafo.vertices)}\n"
            info += f"Aristas: {len(grafo.aristas)}"
            self.lbl_info.config(text=info)
            messagebox.showinfo("Éxito", "Grafo creado exitosamente!")
        else:
            self.lbl_info.config(text="No hay grafo creado")
    
    def _limpiar_enunciado(self):
        """Limpia el área de texto"""
        self.texto_enunciado.delete(1.0, tk.END)
    
    def _cargar_consulta_ejemplo(self, consulta):
        """Carga una consulta de ejemplo"""
        self.entrada_consulta.delete(0, tk.END)
        self.entrada_consulta.insert(0, consulta)
        self._responder_consulta()
    
    def _responder_consulta(self):
        """Responde a la consulta teórica"""
        consulta = self.entrada_consulta.get().strip()
        
        if not consulta:
            messagebox.showwarning("Advertencia", "Por favor, escribe una consulta.")
            return
        
        try:
            respuesta = self.respondedor.responder_pregunta(consulta)
            
            # Habilitar el área de texto para editar
            self.texto_respuesta.config(state='normal')
            self.texto_respuesta.delete(1.0, tk.END)
            self.texto_respuesta.insert(1.0, respuesta)
            self.texto_respuesta.config(state='disabled')
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al procesar consulta: {str(e)}")
    
    def _visualizar_grafo(self):
        """Visualiza el grafo actual"""
        if not self.controlador.grafo_actual:
            messagebox.showwarning("Advertencia", "No hay grafo para visualizar.")
            return
        
        try:
            # Limpiar el frame del gráfico
            for widget in self.frame_grafico.winfo_children():
                widget.destroy()
            
            # Usar el visualizador existente
            self.visualizador = Visualizador()
            layout = self.combo_layout.get()
            self.visualizador.dibujar_grafo(self.controlador.grafo_actual, layout=layout)
            
            # Integrar matplotlib con tkinter
            self.canvas = FigureCanvasTkAgg(self.visualizador.fig, master=self.frame_grafico)
            self.canvas.draw()
            self.canvas.get_tk_widget().pack(fill='both', expand=True)
            
            # Guardar referencia para poder guardar después
            self.figura_actual = self.visualizador.fig
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al visualizar: {str(e)}")
    
    def _guardar_imagen(self):
        """Guarda la imagen del grafo"""
        if not self.figura_actual:
            messagebox.showwarning("Advertencia", "No hay gráfico para guardar.")
            return
        
        try:
            self.visualizador.guardar_imagen("grafo_generado.png")
            messagebox.showinfo("Éxito", "Imagen guardada como 'grafo_generado.png'")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
    
    def _ejecutar_algoritmo(self, algoritmo):
        """Ejecuta un algoritmo sobre el grafo actual"""
        if not self.controlador.grafo_actual:
            messagebox.showwarning("Advertencia", "No hay grafo para ejecutar algoritmos.")
            return
        
        try:
            # Obtener el primer vértice como inicio
            if self.controlador.grafo_actual.vertices:
                primer_vertice = list(self.controlador.grafo_actual.vertices.keys())[0]
                resultado = self.controlador.ejecutar_algoritmo(algoritmo, inicio=primer_vertice)
                
                if resultado:
                    messagebox.showinfo(f"Resultado {algoritmo.upper()}", 
                                      f"Resultado: {resultado}")
                else:
                    messagebox.showwarning("Algoritmo", 
                                         f"No se pudo ejecutar {algoritmo}")
            else:
                messagebox.showwarning("Algoritmo", "El grafo no tiene vértices")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al ejecutar {algoritmo}: {str(e)}")