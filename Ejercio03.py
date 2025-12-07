from graph import build_weighted_city_graph
from graph_traversals import dijkstra_shortest_path

def main():
    print("=== EJERCICIO 3: Dijkstra desde Lima ===")

  
    g = build_weighted_city_graph()

 
    print("\n--- Caminos mínimos (original) ---")
    dist_table = dijkstra_shortest_path(g, "Lima")

    for ciudad, data in dist_table.items():
        distancia, camino = data
        camino_str = " -> ".join(camino)
        print(f"Desde Lima a {ciudad}: distancia = {distancia} km, camino = {camino_str}")

 
    print("\n--- Caminos mínimos después de aumentar peso Lima-Ica ---")

   
    for i, (dest, peso) in enumerate(g.adj_list["Lima"]):
        if dest == "Ica":
            g.adj_list["Lima"][i] = ("Ica", 2000)

    for i, (dest, peso) in enumerate(g.adj_list["Ica"]):
        if dest == "Lima":
            g.adj_list["Ica"][i] = ("Lima", 2000)

   
    dist_table2 = dijkstra_shortest_path(g, "Lima")

    for ciudad, data in dist_table2.items():
        distancia, camino = data
        camino_str = " -> ".join(camino)
        print(f"Desde Lima a {ciudad}: distancia = {distancia} km, camino = {camino_str}")


if __name__ == "__main__":
    main()
