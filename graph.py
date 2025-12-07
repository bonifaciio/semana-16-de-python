class Graph:
    def __init__(self):
        self.adj_list = {}

    # Crear vértice
    def add_vertex(self, v):
        if v not in self.adj_list:
            self.adj_list[v] = []

    # Agregar arista (acepta pesos)
    def add_edge(self, u, v, weight=1):
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj_list[u].append((v, weight))
        self.adj_list[v].append((u, weight))   # grafo no dirigido

    # Vecinos sin pesos → para DFS, BFS, Ejercicio 1 y 2
    def neighbors(self, v):
        return [dest for dest, w in self.adj_list.get(v, [])]

    # Vecinos con pesos → para Dijkstra
    def neighbors_with_weights(self, v):
        return self.adj_list.get(v, [])


# ============================
# EJERCICIO 1 - Grafo Social
# ============================

def build_social_graph():
    g = Graph()

    g.add_edge("Ana", "Luis")
    g.add_edge("Ana", "Marcos")
    g.add_edge("Luis", "Carla")
    g.add_edge("Carla", "Pedro")
    g.add_edge("Marcos", "Pedro")

    return g


# ============================
# EJERCICIO 2 - Aulas
# ============================

def build_unweighted_campus_graph():
    g = Graph()

    g.add_edge("A1", "A2")
    g.add_edge("A2", "LAB1")
    g.add_edge("A1", "A3")
    g.add_edge("A3", "B1")
    g.add_edge("B1", "B2")
    g.add_edge("LAB1", "B2")

    return g


# ============================
# EJERCICIO 3 - Ciudades Pesos
# ============================

def build_weighted_city_graph():
    g = Graph()

    g.add_edge("Lima", "Ica", 300)
    g.add_edge("Ica", "Arequipa", 730)
    g.add_edge("Lima", "Ayacucho", 550)
    g.add_edge("Ayacucho", "Cusco", 550)
    g.add_edge("Lima", "Huancayo", 300)
    g.add_edge("Huancayo", "Cusco", 850)
    g.add_edge("Arequipa", "Cusco", 500)

    return g
