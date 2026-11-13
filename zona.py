class Zona:
    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo  # Artículo 5: núcleo, amortiguamiento o uso múltiple
        self.subzonas = []  # Entrega 5: las zonas que están adentro de esta
        self.animales = []  # Entrega 5: los animales que están en esta zona

    def agregar_subzona(self, zona):
        self.subzonas.append(zona)

    def ubicar(self, animal):
        self.animales.append(animal)

    def mostrar(self, nivel=0):
        # Imprime esta zona con 2 espacios por nivel y se llama a sí misma con cada subzona
        print("  " * nivel + f"{self.nombre} ({self.tipo})")
        for subzona in self.subzonas:
            subzona.mostrar(nivel + 1)

    def contar_animales(self):
        # Los animales de esta zona más los de todas sus subzonas
        total = len(self.animales)
        for subzona in self.subzonas:
            total += subzona.contar_animales()
        return total

    def buscar_sector(self, nombre):
        # Caso base: esta zona se llama así
        if self.nombre == nombre:
            return self
        # Si no, se le pregunta a cada subzona y se devuelve la primera respuesta que no sea None
        for subzona in self.subzonas:
            encontrada = subzona.buscar_sector(nombre)
            if encontrada is not None:
                return encontrada
        return None
