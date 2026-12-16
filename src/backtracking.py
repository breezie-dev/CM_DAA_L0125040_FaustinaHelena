from graph import Graph, load_graph
from kruskal import kruskal, DSU
from prim import prim

def backtracking_mst(g):
    E = sorted(g.edges, key=lambda e: (e[2], e[0], e[1]))
    m, target = len(E), g.n - 1
    best_cost, best_edges, nodes = float("inf"), [], 1

    def makes_cycle(chosen, u, v):
        d = DSU(g.vertices)
        for a, b, _, _ in chosen:
            d.union(a, b)
        return d.find(u) == d.find(v)

    def bound(k, chosen, cost):
        need = target - len(chosen)
        if need > m - k:
            return float("inf")
        return cost + sum(e[2] for e in E[k:k + need])

    def search(k, chosen, cost):
        nonlocal best_cost, best_edges, nodes
        if len(chosen) == target:
            if cost < best_cost - 1e-9:
                best_cost, best_edges = cost, chosen[:]
            return
        if k == m:
            return
        u, v, c, _ = E[k]
        for x in (1, 0):
            if x and makes_cycle(chosen, u, v):
                continue
            new_cost = cost + c * x
            new_chosen = chosen + [E[k]] if x else chosen
            if bound(k + 1, new_chosen, new_cost) >= best_cost - 1e-9:
                continue
            nodes += 1
            search(k + 1, new_chosen, new_cost)

    search(0, [], 0.0)
    return best_edges, round(best_cost, 2), nodes

if __name__ == "__main__":
    full = load_graph("data/dataset.csv")
    pick = ["DC-A", "DC-B", "DC-D", "DC-E", "DC-F", "DC-H"]
    g = Graph()
    for v in pick:
        g.add_vertex(v)
    for e in full.edges:
        if e[0] in pick and e[1] in pick:
            g.add_edge(*e)

    edges, cost, nodes = backtracking_mst(g)
    print("Backtracking:", cost, "| simpul:", nodes)
    print("  ", [f"{u}-{v}" for u, v, _, _ in edges])
    klog, plog = [], []
    print("Kruskal     :", round(kruskal(g, klog)[1], 2), "| sisi diperiksa:", len(klog))
    print("Prim        :", round(prim(g, "DC-A", plog)[1], 2), "| sisi ditambahkan:", len(plog))
