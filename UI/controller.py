import flet as ft
from UI import view
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_tratte(self, e):
        """Funzione che controlla prima se il valore del costo inserito sia valido (es. non deve essere una stringa) e poipopola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Hub presenti * Numero di Tratte * Lista di Tratte che superano il costo indicato come soglia"""
        #controlli su valore input
        input = self._view.guadagno_medio_minimo.value
        try:
            guadagno_medio_minimo = int(input)
            if guadagno_medio_minimo < 0:
                self._view.show_alert('Metti un numero positivo.')
                return
        except (ValueError, TypeError):
            self._view.show_alert('Metti un numero intero valido.')
            return

        self._view.lista_visualizzazione.controls.clear()

        #richiamo i risultati dal model
        grafo = self._model.costruisci_grafo(guadagno_medio_minimo)
        tot_tratte = self._model.get_num_edges(guadagno_medio_minimo)
        tot_hub = self._model.get_num_nodes()

        #titoli gen su totale nodi hub, e totale tratte dato il valore in input
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Hubs: {tot_hub} "))
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Tratte: {tot_tratte} "))
        #info specifiche di ciascuna tratta
        c = 0
        for x,y,z in self._model.G.edges(data=True):        #ciclo per ogni arco all interno degli edge del grafo (costituito da 3 elementi: per questo x,y,z)
            c +=1
            #print(self._model.G[x][y]['n1'])               #primo nome
            #print(self._model.G[y][x]['n2'])               #secondo nome
            #print(self._model.G[x][y]['weight'])           #peso = media tratta
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{c}) {self._model.G[x][y]['n1']} -> {self._model.G[y][x]['n2']} : {self._model.G[x][y]['weight']:.2f}"))

        self._view.update()





