from idlelib.run import interruptible

import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def _operazioni_mostra_coll(self,valore):
        self._view.lista_visualizzazione.controls.clear()
        self._model.costruisci_grafo(valore)
        numero_filiali = self._model.get_num_nodes()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di filiali - {numero_filiali}"))
        numero_collegamenti = self._model.get_num_edges()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di collegamenti - {numero_collegamenti}"))
        self._view.lista_visualizzazione.controls.append(ft.Text(f"I collegamenti che hanno un peso uguale o maggior"
                                                                 f"e al valore minimo inserito:"))
        for arco in self._model.get_all_edges():
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{arco[0]} -> {arco[1]}"))

        self._view.page.update()
    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        try:
            valore = int(self._view.importo_medio_minimo.value)
            self._operazioni_mostra_coll(valore)
        except ValueError:
            try:
                valore = int(self._view.importo_medio_minimo.value)
                self._operazioni_mostra_coll(valore)
            except ValueError:
                self._view.show_alert("Inserire un numero!")
