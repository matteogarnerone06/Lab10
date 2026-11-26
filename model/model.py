from database.dao import DAO
import networkx as nx

from model import bonifico


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._lista = DAO()

    def costruisci_grafo(self,threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        bonifici = self._lista.get_all_bonifici()

        #banche = self._lista.get_all_banca()
        filiali = self._lista.get_all_filiali()
        for filiale in filiali:

            self.G.add_node(filiale)

        stats_archi = {}

        for bonifico in bonifici:
            u = bonifico.id_filiale_origine
            v = bonifico.id_filiale_destinazione
            importo = bonifico.importo


            chiave = tuple(sorted((u, v)))

            if chiave not in stats_archi:
                stats_archi[chiave] = {"collegamenti": 0, "somma_importo": 0.0}

            stats_archi[chiave]["collegamenti"] += 1
            stats_archi[chiave]["somma_importo"] += importo

        for (u, v), dati in stats_archi.items():
            media = dati["somma_importo"] / dati["collegamenti"]
            if media >= threshold:
                self.G.add_edge(
                    u,
                    v,
                    collegamenti=dati["collegamenti"],
                    importo=dati["somma_importo"],
                    media=media,
                )

        # for u, v, attrs in self.G.edges(data=True):
        #     print(u, v, attrs)
        #


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()
    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO

        return self.G.edges()