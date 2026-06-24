class Node:
    def __init__(self, number):
        self.number = number
        self.metadata_edges_src = []
        self.metadata_edges_dst = []

    def __repr__(self):
        return f"Node({self.number})"

