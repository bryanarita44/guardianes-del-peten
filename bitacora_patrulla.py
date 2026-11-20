class BitacoraPatrulla:
    def __init__(self):
        self.entradas = []  # la lista de adentro: la última anotación está al final

    def registrar(self, entrada):
        # Pone la anotación encima de las demás
        self.entradas.append(entrada)

    def deshacer(self):
        # Saca y devuelve la última anotación
        if self.esta_vacia():
            return None
        return self.entradas.pop()

    def ultima(self):
        # Devuelve la de encima sin sacarla
        if self.esta_vacia():
            return None
        return self.entradas[-1]

    def esta_vacia(self):
        return len(self.entradas) == 0

    def mostrar(self):
        # De la más reciente a la más antigua
        for i in range(len(self.entradas) - 1, -1, -1):
            print("  -", self.entradas[i])
