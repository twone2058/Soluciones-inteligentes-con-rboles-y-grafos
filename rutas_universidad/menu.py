# Menu interactivo para consultar rutas entre lugares del campus

from grafo_universidad import construir_campus
from rutas import ruta_mas_corta, listar_lugares, mostrar_ruta
from visualizar import dibujar_campus

def menu():
    campus = construir_campus()
    lugares = sorted(campus.nodes())

    print("=" * 50)
    print("   RUTAS EN EL CAMPUS UNIVERSITARIO")
    print("=" * 50)

    while True:
        print("\nOpciones:")
        print("  1. Ver todos los lugares")
        print("  2. Buscar ruta entre dos lugares")
        print("  3. Visualizar el mapa del campus")
        print("  4. Salir")
        opcion = input("\nElige una opcion (1-4): ").strip()

        if opcion == "1":
            listar_lugares(campus)

        elif opcion == "2":
            listar_lugares(campus)
            print()
            origen  = input("Lugar de origen  : ").strip()
            destino = input("Lugar de destino : ").strip()
            camino, costo = ruta_mas_corta(campus, origen, destino)
            mostrar_ruta(camino, costo)

        elif opcion == "3":
            print("Generando mapa... (se abrira una ventana)")
            dibujar_campus(campus)

        elif opcion == "4":
            print("Hasta luego.")
            break

        else:
            print("Opcion no valida. Elige entre 1 y 4.")

if __name__ == "__main__":
    menu()
