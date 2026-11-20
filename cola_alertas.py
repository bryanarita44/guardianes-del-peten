class ColaAlertas:
    def __init__(self):
        self.alertas = []  # la lista de adentro: la primera que entró está en la posición 0

    def encolar(self, alerta):
        # Agrega la alerta al final de la cola
        self.alertas.append(alerta)

    def atender(self):
        # Saca y devuelve la alerta del frente (la más antigua)
        if self.esta_vacia():
            return None
        return self.alertas.pop(0)

    def siguiente(self):
        # Devuelve la del frente sin sacarla
        if self.esta_vacia():
            return None
        return self.alertas[0]

    def esta_vacia(self):
        return len(self.alertas) == 0

    def tamanio(self):
        return len(self.alertas)
