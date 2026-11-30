import networkx as nx
from flet.core import row

from database.DAO import DAO


class Model:
    def __init__(self):
        self._lista_autori = []
        self._dizionario_autori = {}
        self._grafo = None

    def createGraph(self):
        if len(self._lista_autori) != 0:
            pass
        else:   # Non ancora letti
            self._lista_autori = DAO.read_all_authors()
            for a in self._lista_autori:
                self._dizionario_autori[a.author_id] = a

        # Posso restituire il grafo
        if self._grafo is not None:
            return self._grafo
        # Oppure costruirlo se già non l'ho fatto
        self._grafo = nx.Graph()

        # Aggiungo i nodi
        self._grafo.add_nodes_from(self._lista_autori)
        # Aggiungo gli archi
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        for c in collaborations:
            self._grafo.add_edge(c.a1, c.a2, p = c.p)

        return self._grafo

    def getTopCollaborations(self):
        collabs = DAO.read_all_collaborations(self._dizionario_autori)

        sorted_collabs = sorted(collabs, key = lambda c: c.p, reverse = True)

        top_collabs = []
        for i in range(0,20):
            top_collabs.append(sorted_collabs[i])

        return top_collabs

    def get_authorships(self):
        rows = DAO.read_all_authorships()
        for row in rows:
            publication_id = row['publication_id']
            author_id = row['author_id']
            print(f"{publication_id} {author_id}")

    def createGraphWithSimpleSQL(self):

        self._grafo = nx.Graph()

        # Aggiungo i nodi
        self._grafo.add_nodes_from(self._lista_autori)
        # Aggiungo gli archi
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        for c in collaborations:
            self._grafo.add_edge(c.a1, c.a2, p=c.p)

        return self._grafo



