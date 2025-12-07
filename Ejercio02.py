

from graph import build_unweighted_campus_graph
from graph_traversals import shortest_path_unweighted

def main():
    print("=== EJERCICIO 2: Camino más corto desde A1 ===")

    
    g = build_unweighted_campus_graph()

    dist_table = shortest_path_unweighted(g, "A1")

   

    for salon, data in dist_table.items():
        distancia, camino = data
        camino_str = " -> ".join(camino)
        print(f"Desde A1 a {salon}: distancia = {distancia} pasos, camino = {camino_str}")


if __name__ == "__main__":
    main()
