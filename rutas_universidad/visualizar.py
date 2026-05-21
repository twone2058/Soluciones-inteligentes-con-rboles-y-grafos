# Visualizacion del grafo del campus con matplotlib y networkx

import matplotlib.pyplot as plt
import networkx as nx
from grafo_universidad import construir_campus
from rutas import ruta_mas_corta

def dibujar_campus(campus, camino_resaltado=None):
    # posicion de cada nodo en el dibujo (coordenadas x, y)
    posiciones = {
        "Entrada Principal": (0,   0),
        "Biblioteca":        (-2,  2),
        "Cafeteria":         (2,   2),
        "Bloque A":          (-1,  4),
        "Bloque B":          (1,   4),
        "Laboratorios":      (0,   6),
        "Bienestar":         (4,   3),
        "Parqueadero":       (3,   0),
        "Auditorio":         (-3,  5),
        "Cancha":            (2,   7),
    }

    fig, ax = plt.subplots(figsize=(12, 9))
    ax.set_title("Campus Universitario — Red de Rutas", fontsize=14, pad=15)

    # aristas normales en gris claro
    aristas_normales = list(campus.edges())
    aristas_ruta     = []

    # si hay un camino resaltado, separamos sus aristas
    if camino_resaltado and len(camino_resaltado) > 1:
        aristas_ruta = [
            (camino_resaltado[i], camino_resaltado[i + 1])
            for i in range(len(camino_resaltado) - 1)
        ]
        aristas_normales = [
            a for a in campus.edges()
            if a not in aristas_ruta and (a[1], a[0]) not in aristas_ruta
        ]

    # dibujar aristas normales
    nx.draw_networkx_edges(
        campus, posiciones,
        edgelist=aristas_normales,
        edge_color="#CCCCCC",
        width=2,
        ax=ax
    )

    # dibujar aristas de la ruta resaltada en naranja
    if aristas_ruta:
        nx.draw_networkx_edges(
            campus, posiciones,
            edgelist=aristas_ruta,
            edge_color="#E67E22",
            width=4,
            ax=ax
        )

    # color de nodos: azul normal, naranja si estan en la ruta
    colores = []
    for nodo in campus.nodes():
        if camino_resaltado and nodo in camino_resaltado:
            colores.append("#E67E22")
        else:
            colores.append("#2E86C1")

    nx.draw_networkx_nodes(
        campus, posiciones,
        node_color=colores,
        node_size=800,
        ax=ax
    )

    # etiquetas de los nodos
    nx.draw_networkx_labels(
        campus, posiciones,
        font_size=8,
        font_color="white",
        font_weight="bold",
        ax=ax
    )

    # pesos de las aristas
    pesos = nx.get_edge_attributes(campus, 'weight')
    nx.draw_networkx_edge_labels(
        campus, posiciones,
        edge_labels={k: f"{v}m" for k, v in pesos.items()},
        font_size=7,
        ax=ax
    )

    ax.axis("off")
    plt.tight_layout()
    plt.savefig("campus.png", dpi=150, bbox_inches="tight")
    plt.show()
    print("Imagen guardada como campus.png")


if __name__ == "__main__":
    campus = construir_campus()

    # mostramos la ruta de Entrada Principal a Laboratorios resaltada
    origen  = "Entrada Principal"
    destino = "Laboratorios"
    camino, costo = ruta_mas_corta(campus, origen, destino)

    if camino:
        print(f"Ruta resaltada: {' -> '.join(camino)} ({costo}m)")

    dibujar_campus(campus, camino_resaltado=camino)
