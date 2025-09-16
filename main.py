import tkinter as tk
from interfaz.ventana_principal import VentanaPrincipal

def main():
    """Función principal que inicia la aplicación"""
    try:
        # Crear ventana principal
        root = tk.Tk()
        root.title("Sistema de Grafos y Digrafos")
        
        # Crear la aplicación
        app = VentanaPrincipal(root)
        
        # Centrar la ventana
        root.eval('tk::PlaceWindow . center')
        
        # Iniciar el loop principal
        root.mainloop()
        
    except Exception as e:
        print(f"Error al iniciar la aplicación: {e}")
        input("Presiona Enter para salir...")

if __name__ == "__main__":
    main()