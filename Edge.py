class Edge:
    def __init__(self, fragment):
        self.fragment = fragment
        self.metadata_src = fragment[0:2]
        self.metadata_dst = fragment[-2:]
        self.used = False

    def __repr__(self):
        return f"{self.metadata_src} => {self.fragment} => {self.metadata_dst}"