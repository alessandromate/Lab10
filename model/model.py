from networkx.utils.random_sequence import weighted_choice

from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._tratte = None
        self._tot_tratte = None
        self._tot_hub = None

    def costruisci_grafo(self, guadagno_medio_minimo):
        """Costruisce il grafo (self.G) inserendo tutti gli Hub (i nodi) presenti e filtrando le Tratte conguadagno medio per spedizione >= guadagno_medio_minimo (euro)"""
        self._tratte =  DAO.get_tratte(guadagno_medio_minimo)             #sono già filtrate per soglia media
        self.G.clear()
        for tratta in self._tratte.values():
            self.G.add_edge(tratta.id1, tratta.id2, weight = tratta.media_tratta, n1 = tratta.nome_hub1, n2 = tratta.nome_hub2)
        print(self.G.edges)
        return self._tratte

    def get_num_edges(self, guadagno_medio_minimo):
        """Restituisce il numero di Tratte (edges) del grafo:return: numero di edges del grafo"""
        tot_tratte = DAO.get_tot_tratte(guadagno_medio_minimo)      #scalare
        return tot_tratte

    def get_num_nodes(self):
        """Restituisce il numero di Hub (nodi) del grafo:return: numero di nodi del grafo"""
        tot_hub = DAO.get_tot_hub()
        return tot_hub

    def get_all_edges(self):
        """Restituisce tutte le Tratte (gli edges) con i corrispondenti pesi:return: gli edges del grafo con gli attributi (il weight)"""

