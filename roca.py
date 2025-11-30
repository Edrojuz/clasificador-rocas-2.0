class Roca:
    def __init__(self, color, textura, tamano_grano):
        self.color = color
        self.textura = textura
        self.tamano_grano = tamano_grano

    def clasificar(self):
        # Clasificación simplificada por textura y tamaño de grano
        if self.textura in ["Vítrea", "Afanítica", "Fanerítica"]:
            return f"Ígnea - Textura {self.textura}"
        if self.tamano_grano in ["Grueso", "Medio", "Fino"]:
            return f"Sedimentaria - Tamaño de grano {self.tamano_grano}"
        if self.textura in ["Foliada", "No foliada"]:
            return f"Metamórfica - Textura {self.textura}"
        return "Clasificación desconocida"

    def __str__(self):
        return (f"Color: {self.color}\n"
                f"Textura: {self.textura}\n"
                f"Tamaño de grano: {self.tamano_grano}\n"
                f"Clasificación: {self.clasificar()}\n{'-'*30}")
