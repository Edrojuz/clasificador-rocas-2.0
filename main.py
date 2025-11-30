# main.py
from gestor_rocas import GestorRocas
from roca import Roca

def seleccionar_opcion(lista_propiedades, nombre_propiedad):
    while True:
        print(f"\nElige {nombre_propiedad}:")
        for i, item in enumerate(lista_propiedades, start=1):
            print(f"{i}. {item}")
        try:
            opcion = int(input(f"Número de {nombre_propiedad}: "))
            if 1 <= opcion <= len(lista_propiedades):
                return lista_propiedades[opcion - 1]
            else:
                print(f"Error: Debes ingresar un número entre 1 y {len(lista_propiedades)}.")
        except ValueError:
            print("Error: Debes ingresar un número válido.")

def menu():
    gestor = GestorRocas()

    colores = ["Negro", "Gris", "Blanco", "Marrón", "Rojo"]
    texturas = ["Vítrea", "Afanítica", "Fanerítica", "Foliada", "No foliada"]
    tamanos = ["Fino", "Medio", "Grueso"]

    while True:
        print("\n=== Clasificador de Muestras de Roca ===")
        print("1. Agregar muestra")
        print("2. Listar muestras")
        print("3. Modificar muestra")
        print("4. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            color = seleccionar_opcion(colores, "el color")
            textura = seleccionar_opcion(texturas, "la textura")
            tamano = seleccionar_opcion(tamanos, "el tamaño de grano")
            roca = Roca(color, textura, tamano)
            gestor.agregar_roca(roca)
            print(f"\nMuestra agregada y clasificada automáticamente: {roca.clasificar()}")

        elif opcion == "2":
            gestor.listar_rocas()

        elif opcion == "3":
            gestor.listar_rocas()
            try:
                idx = int(input("Ingresa el número de la muestra a modificar: ")) - 1
                color = seleccionar_opcion(colores, "el nuevo color")
                textura = seleccionar_opcion(texturas, "la nueva textura")
                tamano = seleccionar_opcion(tamanos, "el nuevo tamaño de grano")
                gestor.modificar_roca(idx, color=color, textura=textura, tamano=tamano)
            except ValueError:
                print("Error: ingreso inválido.")
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    menu()
