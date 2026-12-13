import os
import tkinter as tk
from tkinter import ttk
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

# X = 16 (X % 6 = 4 -> oranj, albastru, marker punct '.'), Y = 7
X = 16
Y = 7


def citeste_csv():
    cale = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.csv")
    return pd.read_csv(cale)


def grafic_toate(df):
    fig = Figure(figsize=(9, 5), dpi=100)
    ax = fig.add_subplot(111)
    df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot(ax=ax)
    ax.set_title("Toate valorile (Durata, Puls, MaxPuls, Calorii)")
    ax.set_xlabel("Index")
    ax.set_ylabel("Valoare")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.tight_layout()
    return fig


def grafic_primele_x(df):
    fig = Figure(figsize=(9, 5), dpi=100)
    ax = fig.add_subplot(111)
    df.head(X)[["Durata", "Puls", "Calorii"]].plot(ax=ax, marker="o", markersize=4)
    ax.set_title(f"Primele {X} valori (Durata, Puls, Calorii)")
    ax.set_xlabel("Index")
    ax.set_ylabel("Valoare")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.tight_layout()
    return fig


def grafic_ultimele_y(df):
    fig = Figure(figsize=(9, 5), dpi=100)
    ax = fig.add_subplot(111)
    ultimele = df.tail(Y)
    # X % 6 == 4 -> oranj, albastru si marker punct '.'
    ax.plot(ultimele.index, ultimele["Durata"], color="orange", marker=".", markersize=10, label="Durata")
    ax.plot(ultimele.index, ultimele["Puls"], color="blue", marker=".", markersize=10, label="Puls")
    ax.set_title(f"Ultimele {Y} valori (Durata si Puls)")
    ax.set_xlabel("Index")
    ax.set_ylabel("Valoare")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    return fig


def adauga_tab(notebook, titlu, fig):
    tab = ttk.Frame(notebook)
    notebook.add(tab, text=titlu)
    canvas = FigureCanvasTkAgg(fig, master=tab)
    canvas.draw()
    toolbar = NavigationToolbar2Tk(canvas, tab)
    toolbar.update()
    toolbar.pack(side=tk.TOP, fill=tk.X)
    canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)


if __name__ == "__main__":
    df = citeste_csv()
    root = tk.Tk()
    root.title("Problema 2 - Tkinter (Popescu Constantin-Denis)")
    root.geometry("950x600")

    nb = ttk.Notebook(root)
    nb.pack(fill=tk.BOTH, expand=True)

    adauga_tab(nb, "Toate valorile", grafic_toate(df))
    adauga_tab(nb, f"Primele {X} valori", grafic_primele_x(df))
    adauga_tab(nb, f"Ultimele {Y} valori", grafic_ultimele_y(df))

    root.mainloop()
