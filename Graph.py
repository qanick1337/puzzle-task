from Edge import Edge
from Node import Node

class Graph:
    def __init__(self):
        self.nodes = {}
        self.edges = []

    def add_edge(self, fragment):
        edge = Edge(fragment)

        if edge.metadata_src not in self.nodes:
            self.nodes[edge.metadata_src] = Node(edge.metadata_src)
        if edge.metadata_dst not in self.nodes:
            self.nodes[edge.metadata_dst] = Node(edge.metadata_dst)

        # Додаємо в список вершин інформацію про ребра, які починаються/закінчуються з потрібного нам числа-вершини
        self.nodes[edge.metadata_src].metadata_edges_src.append(edge)
        self.nodes[edge.metadata_dst].metadata_edges_dst.append(edge)

        self.edges.append(edge)

    def print_stats(self):
        print(f"Вершин: {len(self.nodes)}")
        print(f"Ребер:  {len(self.edges)}")
        for label, node in self.nodes.items():
            print(f"  {node} виходять з {len(node.metadata_edges_src)} входять в {len(node.metadata_edges_dst)} ")

    def find_longest_chain(self):
        best_chain = []

        def dfs(current_node, current_chain):
            nonlocal best_chain

            if len(current_chain) > len(best_chain):
                best_chain = current_chain[:]

            for edge in current_node.metadata_edges_src:
                if not edge.used:
                    edge.used = True
                    string_to_add = str(edge.fragment)

                    if len(current_chain) == 0:
                        current_chain.append(string_to_add)
                    else:
                        current_chain.append(string_to_add[2:])

                    next_node = self.nodes[edge.metadata_dst]
                    dfs(next_node, current_chain)

                    edge.used = False
                    current_chain.pop()
        start_nodes = [ node for node in self.nodes.values() if len(node.metadata_edges_dst) == 0]

        for start in start_nodes:
            dfs(start, [])

        return best_chain