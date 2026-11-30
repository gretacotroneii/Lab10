from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()

        # Recuperiamo tutte le filiali dal DAO (dizionario id --> oggetto Filiale)
        self._nodes=DAO.get_all_filiali()
        for f in self._nodes.values():
            self.G.add_node(f)

        # Recupero i collegamenti
        self._edges=DAO.get_collegamenti()
        for f1_id, f2_id, tot_importo, num_bonifici in self._edges:
            media=tot_importo/num_bonifici
            if media>=threshold:
                u=self._nodes[f1_id]
                v=self._nodes[f2_id]
                self.G.add_edge(u,v,weight=media)


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()


    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return [(u, v, data['weight']) for u,v,data in self.G.edges(data=True)]
