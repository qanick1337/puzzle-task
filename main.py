import re
from pathlib import Path
from Edge import Edge

from Graph import Graph

file_path = Path(__file__).parent / "source.txt"

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

matches = re.findall(r"^([^\r\n]+)", content, flags=re.MULTILINE)

numbers_dict = {}

graph = Graph()

for i in range(0,len(matches)):
    edge_to_add = Edge(matches[i])
    graph.add_edge(edge_to_add.fragment)

graph.print_stats()

chain = graph.find_longest_chain()

print(f"\nНайдовший ланцюжок: {len(chain)} фрагментів")
res = "".join(edge for edge in chain)
print(res)
