class Arista:
    def __init__(self, origen, destino, peso=1, dirigida=False):
        self.origen = origen
        self.destino = destino
        self.peso = peso
        self.dirigida = dirigida
    
    def obtener_vertices(self):
        return (self.origen, self.destino)
    
    def __str__(self):
        direccion = "→" if self.dirigida else "—"
        return f"{self.origen} {direccion} {self.destino} (peso: {self.peso})"
    
    def __repr__(self):
        return self.__str__()
    
    def __hash__(self):
        return hash((self.origen, self.destino, self.peso, self.dirigida))
    
    def __eq__(self, other):
        return (isinstance(other, Arista) and 
                self.origen == other.origen and
                self.destino == other.destino and
                self.peso == other.peso and
                self.dirigida == other.dirigida)