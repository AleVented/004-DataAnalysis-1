"""
MAIN DEL PROGETTO DI ANALISI DATI
Autore: Alessio
Struttura a menu testuale con sottomenu.
Compatibile con:
- DataLoader
- DataCleaner
- DataAnalyzer
- DataVisualizer
- DataExporter
- SimplePredictor
"""

import pandas as pd
import matplotlib.pyplot as plt

from data_loader import DataLoader
from data_cleaner import DataCleaner
from data_analyzer import DataAnalyzer
from data_visualizer import DataVisualizer
from data_exporter import DataExporter
from predictor import SimplePredictor


# ============================================================
# FUNZIONE MENU GENERALE
# ============================================================
def main():
    loader = DataLoader()
    cleaner = None
    analyzer = None
    visualizer = None
    exporter = None
    predictor = None

    df = None

    while True:
        print("\n==============================")
        print("  MENU PRINCIPALE – PROGETTO")
        print("==============================")
        print("1) Carica dataset")
        print("2) Pulisci dati")
        print("3) Analizza dataset")
        print("4) Visualizza grafici")
        print("5) Esporta dati e analisi")
        print("6) Modello di predizione")
        print("0) Esci")
        print("==============================")

        scelta = input("Seleziona un'opzione: ")

        # ----------------------------------------------------
        # 0) USCITA
        # ----------------------------------------------------
        if scelta == "0":
            print("\nUscita dal programma...")
            break

        # ----------------------------------------------------
        # 1) CARICA DATASET
        # ----------------------------------------------------
        elif scelta == "1":
            path = input("\nInserisci il percorso del file CSV: ")

            loader = DataLoader(path)
            df = loader.load_data()

            if loader.is_loaded():
                print("\nDataset caricato correttamente!")
                loader.show_head()
                cleaner = DataCleaner(df)
                analyzer = DataAnalyzer(df)
                visualizer = DataVisualizer(df)
                exporter = DataExporter(df)

        # ----------------------------------------------------
        # 2) PULIZIA DATI
        # ----------------------------------------------------
        elif scelta == "2":
            if df is None:
                print("\n⚠ Carica prima un dataset (opzione 1).")
                continue

            while True:
                print("\n---- SOTTOMENU PULIZIA DATI ----")
                print("1) Converti tipi di dato")
                print("2) Riempi valori mancanti")
                print("3) Rimuovi duplicati")
                print("4) Rimuovi valori negativi")
                print("5) Rimuovi valori 'Unknown'")
                print("6) Pulizia completa")
                print("7) Riepilogo pulizia")
                print("0) Torna al menu principale")

                s = input("Scegli un'opzione: ")

                if s == "0": break
                elif s == "1":
                    df = cleaner.clean_data_types()
                elif s == "2":
                    df = cleaner.fill_missing_values()
                elif s == "3":
                    df = cleaner.remove_duplicates()
                elif s == "4":
                    df = cleaner.remove_negatives_values()
                elif s == "5":
                    df = cleaner.remove_unknown_values()
                elif s == "6":
                    df = cleaner.full_clean()
                elif s == "7":
                    cleaner.summary()
                else:
                    print("Scelta non valida.")

                # Aggiorno classi col nuovo df
                analyzer.df = df
                visualizer.df = df
                exporter.df = df
                

        # ----------------------------------------------------
        # 3) ANALISI DATI
        # ----------------------------------------------------
        elif scelta == "3":
            if df is None:
                print("\n⚠ Carica prima un dataset (opzione 1).")
                continue

            while True:
                print("\n---- SOTTOMENU ANALISI ----")
                print("1) Descrizione statistica")
                print("2) Valori mancanti")
                print("3) Tipi di dato")
                print("4) Matrice correlazioni")
                print("5) Analisi completa")
                print("6) Media per genere")
                print("7) Uso dispositivi per genere")
                print("8) Top 5 luoghi")
                print("0) Torna indietro")

                s = input("Scelta: ")

                if s == "0": break
                elif s == "1":
                    print(analyzer.get_description())
                elif s == "2":
                    print(analyzer.get_missing_values())
                elif s == "3":
                    print(analyzer.get_dtypes())
                elif s == "4":
                    print(analyzer.get_correlations())
                elif s == "5":
                    print(analyzer.complete_analysis())
                elif s == "6":
                    print(analyzer.get_mean_by_gender())
                elif s == "7":
                    print(analyzer.get_usage_by_gender())
                elif s == "8":
                    print(analyzer.get_top_locations())
                else:
                    print("Scelta non valida.")

        # ----------------------------------------------------
        # 4) VISUALIZZAZIONE GRAFICI
        # ----------------------------------------------------
        elif scelta == "4":
            if df is None:
                print("\n⚠ Carica prima un dataset (opzione 1).")
                continue

            while True:
                print("\n---- SOTTOMENU GRAFICI ----")
                print("1) Distribuzione colonna")
                print("2) Matrice correlazione")
                print("3) Missing values")
                print("4) Confronto per genere")
                print("5) Top 5 luoghi")
                print("6) Scatter plot")
                print("0) Torna indietro")

                s = input("Scelta: ")

                if s == "0": 
                    break

                fig = None  # per salvare la figura

                # Richiesta colonna per alcuni grafici
                if s in ["1", "4", "6"]:
                    col = input("Inserisci il nome della colonna: ")

                if s == "1":
                    fig = visualizer.plot_distribution(col)
                elif s == "2":
                    fig = visualizer.plot_correlation_matrix()
                elif s == "3":
                    fig = visualizer.plot_missing_values()
                elif s == "4":
                    fig = visualizer.plot_gender_comparison(col)
                elif s == "5":
                    top = DataAnalyzer(df).get_top_locations()
                    fig = visualizer.plot_top_location(top)
                elif s == "6":
                    col2 = input("Seconda colonna: ")
                    fig = visualizer.plot_scatter(col, col2)
                else:
                    print("Scelta non valida.")
                    continue

                # Chiedo se salvare
                if fig is not None:
                    save = input("Vuoi salvare il grafico? (s/n): ").lower()
                    if save == "s":
                        filename = input("Nome file (esempio: grafico.jpeg): ")
                        exporter.save_figure(fig, filename)
                else:
                    print("Grafico non creato.")

        # ----------------------------------------------------
        # 5) ESPORTAZIONE DATI
        # ----------------------------------------------------
        elif scelta == "5":
            if df is None:
                print("\n⚠ Carica prima un dataset (opzione 1).")
                continue

            while True:
                print("\n---- SOTTOMENU ESPORTAZIONE ----")
                print("1) Esporta dataframe in JSON")
                print("2) Esporta dataframe in TXT")
                print("3) Esporta analisi completa in JSON")
                print("0) Torna indietro")

                s = input("Scelta: ")

                if s == "0": break
                elif s == "1":
                    exporter.export_to_json()
                elif s == "2":
                    exporter.export_to_txt()
                elif s == "3":
                    exporter.export_analysis_to_json(DataAnalyzer(df).complete_analysis())
                else:
                    print("Scelta non valida.")

        # ----------------------------------------------------
        # 6) PREDICTOR
        # ----------------------------------------------------
        elif scelta == "6":
            if df is None:
                print("\n⚠ Carica prima un dataset (opzione 1).")
                continue

            predictor = SimplePredictor(df)

            print("\nAddestramento modello...")
            predictor.train()

            print("Modello addestrato.")
            x = float(input("\nInserisci valore per la predizione dell'età: "))
            print("Età predetta:", predictor.predict_age(x))

        # ----------------------------------------------------
        else:
            print("Scelta non valida.")


# ============================================================
# AVVIO PROGRAMMA
# ============================================================
if __name__ == "__main__":
    main()
