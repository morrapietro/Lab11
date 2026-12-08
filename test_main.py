'''
from database.dao import DAO

stazioni = DAO.read_stazioni()
print(f"tutte le stazioni: ")
for s in stazioni:
    print(s)

print(" ")

tratte = DAO.read_tratte()
print(f"tutte le tratte: ")
for t in tratte:
    print(t)
'''

from model.model import Model

m = Model()

'''
m.build_graph(1960)
print(f"anno : 1960 \n"
      f"Nodi: {m.G.number_of_nodes()},"
      f"Archi: {m.G.number_of_edges()}")

print()

m.build_graph(2000)
print(f"anno : 2000 \n"
      f"Nodi: {m.G.number_of_nodes()},"
      f"Archi: {m.G.number_of_edges()}")
'''

m.build_graph(1960)
print(f"anno : 1960 \n"
      f"Nodi: {m.G.number_of_nodes()},"
      f"Archi: {m.G.number_of_edges()}")

print("Componenti connesse:", m.get_num_connected_components())
for s in m.get_nodes():
    print(s.nome, "-", m.get_num_neighbors(s))


###################################################################################################

start = m.get_nodes()[0]
a = m.get_reachable_bfs_tree(start)
b = m.get_reachable_iterative(start)
print(start.nome, "->", len(a), "stazioni (bfs_tree),", len(b), "stazioni (iterativo)")
print("Stesso risultato?", set(a) == set(b))