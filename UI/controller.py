import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """

        # Leggo il valore dal campo di testo definito in view.py
        soglia_str=self._view.importo_medio_minimo.value

        if not soglia_str:
            self._view.show_alert('Inserire un valore numerico valido per la soglia')
            self._view.update()
            return

        try:
            threshold = float(soglia_str)
        except ValueError:
            self._view.show_alert("Il valore inserito deve essere un numero valido.")
            self._view.update()
            return

        # 1. Costruzione del grafo nel model in base alla soglia
        self._model.costruisci_grafo(threshold)

        # 2. Recupero dei dati dal model
        num_nodes = self._model.get_num_nodes()
        num_edges = self._model.get_num_edges()
        edges = self._model.get_all_edges()

        # 3. Pulizia e popolamento della ListView nella View
        self._view.lista_visualizzazione.controls.clear()

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali: {num_nodes}", weight=ft.FontWeight.BOLD)
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {num_edges}", weight=ft.FontWeight.BOLD)
        )

        # Aggiunta dei singoli collegamenti formattati come nell'esempio grafico
        for i, (u, v, weight) in enumerate(edges, start=1):
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{i}) [{u.nome} ({u.provincia})] -> [{v.nome} ({v.provincia})] -- Importo medio per bonifico: € {weight:.2f}")
                )

         # Aggiornamento della pagina
        self._view.update()

