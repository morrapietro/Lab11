import networkx as nx
from database.dao import DAO
from collections import deque

class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._lista_tratte = []
        self._lista_stazioni = []
        self._dizionario_stazioni = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()

        # Costruisco lista e dizionario con le stazioni
        # ACHTUNG ACHTUNG: le stazioni non dipendono dall'anno -> le leggo una volta
        #                  e le tengo (caching)
        if len(self._lista_stazioni) == 0:
            self._lista_stazioni = DAO.read_stazioni()
            for s in self._lista_stazioni:
                self._dizionario_stazioni[s.id] = s

        # Costruisco lista con le tratte e archi tra le stazioni
        #  # ACHTUNG ACHTUNG: le tratte dipendono dall'anno, quindi devo rileggerle a ogni chiamata
        self._lista_tratte = DAO.read_tratte(year)
        for t in self._lista_tratte:
            s1 = self._dizionario_stazioni[t.id_stazione1]
            s2 = self._dizionario_stazioni[t.id_stazione2]
            self.G.add_edge(s1, s2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)

        if set(a) == set(b):
            return a

    def get_reachable_bfs_tree(self, start):

        albero = nx.bfs_tree(self.G, start)
        raggiungibili = list(albero)
        raggiungibili.remove(start)
        return raggiungibili


    def get_reachable_iterative(self, start):
        visitati = {start}
        da_visitare = deque([start])

        while len(da_visitare) > 0:
            nodo = da_visitare.popleft()
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    visitati.add(vicino)
                    da_visitare.append(vicino)

        visitati.remove(start)
        return list(visitati)



