# Calculo de rutas entre lugares del campus
# Usa el algoritmo de Dijkstra para encontrar el camino mas corto

import networkx as nx
from grafo_universidad import construir_campus

def ruta_mas_corta(campus, origen, destino):
    try:
        # dijkstra busca el camino con menor suma de pesos
        camino = nx.dijkstra_path(campus, origen, destino, weight='weight')
        costo  = nx.dijkstra_path_length(campus, origen, destino, weight='weight')
        return camino, costo
    except nx.NetworkXNoPath:
        return None, None
    except nx.NodeNotFound as e:
        print(f"Lugar no encontrado: {e}")
        return None, None

def listar_lugares(campus):
    print("\nLugares disponibles en el campus:")
    for i, lugar in enumerate(sorted(campus.nodes()), 1):
        print(f"  {i:2}. {lugar}")

def mostrar_ruta(camino, costo):
    if camino is None:
        print("No existe una ruta entre esos lugares.")
        return
    print(f"\nRuta encontrada:")
    print("  " + " -> ".join(camino))
    print(f"  Distancia total: {costo} metros")

if __name__ == "__main__":
    campus = construir_campus()

    listar_lugares(campus)

    # ejemplos de rutas
    casos = [
        ("Entrada Principal", "Laboratorios"),
        ("Parqueadero",       "Cancha"),
        ("Cafeteria",         "Auditorio"),
    ]

    for origen, destino in casos:
        print(f"\nRuta de '{origen}' a '{destino}':")
        camino, costo = ruta_mas_corta(campus, origen, destino)
        mostrar_ruta(camino, costo)
