from graph import build_social_graph
from graph_traversals import dfs, bfs

def main():
    print("=== EJERCICIO 1: Red de Amigos (DFS vs BFS) ===")

    g = build_social_graph()

    dfs_result = dfs(g, "Ana")
    print("DFS desde Ana:", " -> ".join(dfs_result))

    bfs_result = bfs(g, "Ana")
    print("BFS desde Ana:", " -> ".join(bfs_result))

if __name__ == "__main__":
    main()
