import json
from roca import Roca

class GestorRocas:
    def __init__(self, archivo="rocas.json"):
        self.archivo = archivo
        self.rocas = []
        self.cargar()

    def agregar_roca(self, roca: Roca):
        self.rocas.append(roca)
        self.guardar()

    def listar_rocas(self):
        if not self.rocas:
            print("No hay rocas registradas.\n")
            return
        print("\n=== Lista de muestras clasificadas ===")
        for i, r in enumerate(self.rocas, start=1):
            print(f"Muestra #{i}")
            print(r)

    def modificar_roca(self, indice, color=None, textura=None, tamano=None):
        """Modifica propiedades de una roca existente y se reclasifica automáticamente"""
        if 0 <= indice < len(self.rocas):
            roca = self.rocas[indice]
            if color: roca.color = color
            if textura: roca.textura = textura
            if tamano: roca.tamano_grano = tamano
            self.guardar()
            print(f"\nMuestra #{indice+1} modificada. Nueva clasificación: {roca.clasificar()}")
        else:
            print("Error: índice inválido.")

    def guardar(self):
        lista = [r.__dict__ for r in self.rocas]
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump(lista, f, ensure_ascii=False, indent=4)

    def cargar(self):
        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                lista = json.load(f)
                self.rocas = [Roca(**d) for d in lista]
        except FileNotFoundError:
            self.rocas = []
        except json.JSONDecodeError:
            print("Advertencia: archivo corrupto. Se reinicia la lista de rocas.")
            self.rocas = []

