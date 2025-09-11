class Vertice:
    def __init__(self, id, etiqueta=None, datos=None):
        self.id = id
        self.etiqueta = etiqueta or f"V{id}"
        self.datos = datos or {}
        self.vecinos = set()
        self.grado_entrada = 0
        self.grado_salida = 0
    
    def agregar_vecino(self, vertice_id, peso=1, dirigido=False):
        if dirigido:
            self.grado_salida += 1
        else:
            self.grado_entrada += 1
            self.grado_salida += 1
        
        self.vecinos.add((vertice_id, peso))
    
    def obtener_grado(self):
        return self.grado_entrada + self.grado_salida
    
    def __str__(self):
        return f"Vertice({self.id}, '{self.etiqueta}')"
    
    def __repr__(self):
        return self.__str__()
    
    def __hash__(self):
        return hash(self.id)
    
    def __eq__(self, other):
        return isinstance(other, Vertice) and self.id == other.id