# Modelo del grafo: nodos y aristas del campus universitario
# Cada lugar es un nodo, cada camino entre lugares es una arista con peso (metros)

import networkx as nx

def construir_campus():
    campus = nx.Graph()

    # nodos: lugares del campus
    lugares = [
        "Entrada Principal",
        "Biblioteca",
        "Cafeteria",
        "Bloque A",
        "Bloque B",
        "Laboratorios",
        "Bienestar",
        "Parqueadero",
        "Auditorio",
        "Cancha",
    ]
    campus.add_nodes_from(lugares)

    # aristas: caminos entre lugares con distancia en metros
    caminos = [
        ("Entrada Principal", "Biblioteca",    120),
        ("Entrada Principal", "Cafeteria",      80),
        ("Entrada Principal", "Parqueadero",    60),
        ("Biblioteca",        "Bloque A",       90),
        ("Biblioteca",        "Auditorio",     110),
        ("Cafeteria",         "Bloque A",       70),
        ("Cafeteria",         "Bienestar",      50),
        ("Bloque A",          "Bloque B",       40),
        ("Bloque A",          "Laboratorios",   85),
        ("Bloque B",          "Laboratorios",   55),
        ("Bloque B",          "Auditorio",      95),
        ("Laboratorios",      "Cancha",        130),
        ("Bienestar",         "Cancha",        100),
        ("Parqueadero",       "Bloque B",      150),
        ("Auditorio",         "Cancha",         75),
    ]
    campus.add_weighted_edges_from(caminos)

    return campus
