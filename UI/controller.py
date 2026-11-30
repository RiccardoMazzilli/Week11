from binascii import a2b_qp

import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handleCreateGraph(self, e):
        grafo = self.model.createGraph()

        self._view.lst_result.controls.clear()  # Svuoto la lista
        self._view.lst_result.controls.append(ft.Text(f"{grafo}"))

        top_collabs = self._model.getTopCollaborations()
        for collab in top_collabs:
            self._view.lst_result.controls.append(ft.Text(f"{collab}"))
            self._view.update_page()




    def handleConnectedComponent(self, e):
        pass
