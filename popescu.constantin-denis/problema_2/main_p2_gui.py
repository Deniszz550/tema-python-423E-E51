import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

import grafice

if __name__ == "__main__":
    df = grafice.load_data()

    fereastra = tk.Tk()
    fereastra.title("Problema 2 - Grafice (Popescu Constantin-Denis, E51)")
    fereastra.geometry("900x560")

    notebook = ttk.Notebook(fereastra)
    notebook.pack(fill="both", expand=True)

    # Tab 1: Toate valorile
    tab1 = ttk.Frame(notebook)
    notebook.add(tab1, text="Toate valorile")
    canvas1 = FigureCanvasTkAgg(grafice.plot_toate(df), master=tab1)
    canvas1.draw()
    canvas1.get_tk_widget().pack(fill="both", expand=True)

    # Tab 2: Primele 16 valori
    tab2 = ttk.Frame(notebook)
    notebook.add(tab2, text="Primele 16 valori")
    canvas2 = FigureCanvasTkAgg(grafice.plot_primele(df), master=tab2)
    canvas2.draw()
    canvas2.get_tk_widget().pack(fill="both", expand=True)

    # Tab 3: Ultimele 7 valori
    tab3 = ttk.Frame(notebook)
    notebook.add(tab3, text="Ultimele 7 valori")
    canvas3 = FigureCanvasTkAgg(grafice.plot_ultimele(df), master=tab3)
    canvas3.draw()
    canvas3.get_tk_widget().pack(fill="both", expand=True)

    fereastra.mainloop()
