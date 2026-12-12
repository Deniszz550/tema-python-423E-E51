import os
import tkinter as tk
from tkinter import ttk
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

# Parametrii studentului: Popescu Constantin-Denis (tabel: Popescu Costantin-Denis)
# X = 15 (X % 6 == 3 -> oranj, verde, marker plus '+')
# Y = 7  (Popescu -> ultimele 7 valori)
X = 15
Y = 7


def load_data():
    """Incarca data.csv relativ fata de locatia scriptului curent."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "data.csv")
    return pd.read_csv(csv_path)


def create_all_values_figure(df):
    """Grafic 1: Toate valorile pentru toate coloanele din CSV."""
    fig = Figure(figsize=(9, 5), dpi=100)
    ax = fig.add_subplot(111)
    df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot(ax=ax)
    ax.set_title("Toate valorile (Durata, Puls, MaxPuls, Calorii)")
    ax.set_xlabel("Index inregistrare")
    ax.set_ylabel("Valoare")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="upper right")
    fig.tight_layout()
    return fig


def create_first_x_figure(df, x_count):
    """Grafic 2: Primele X valori pentru coloanele Durata, Puls, Calorii."""
    fig = Figure(figsize=(9, 5), dpi=100)
    ax = fig.add_subplot(111)
    df.head(x_count)[["Durata", "Puls", "Calorii"]].plot(ax=ax, marker="o", markersize=4)
    ax.set_title(f"Primele X={x_count} valori (Durata, Puls, Calorii)")
    ax.set_xlabel("Index inregistrare")
    ax.set_ylabel("Valoare")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="upper right")
    fig.tight_layout()
    return fig


def create_last_y_figure(df, y_count):
    """Grafic 3: Ultimele Y valori pentru Durata si Puls (X % 6 == 3: oranj, verde, marker '+')."""
    fig = Figure(figsize=(9, 5), dpi=100)
    ax = fig.add_subplot(111)
    tail_df = df.tail(y_count)
    ax.plot(
        tail_df.index,
        tail_df["Durata"],
        color="orange",
        marker="+",
        markersize=10,
        markeredgewidth=2,
        label="Durata",
    )
    ax.plot(
        tail_df.index,
        tail_df["Puls"],
        color="green",
        marker="+",
        markersize=10,
        markeredgewidth=2,
        label="Puls",
    )
    ax.set_title(f"Ultimele Y={y_count} valori (Durata - oranj, Puls - verde, marker '+')")
    ax.set_xlabel("Index inregistrare")
    ax.set_ylabel("Valoare")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="best")
    fig.tight_layout()
    return fig


def add_chart_tab(notebook, title, figure):
    """Adauga un tab in Notebook cu graficul Matplotlib si bara de unelte (zoom/save)."""
    frame = ttk.Frame(notebook)
    notebook.add(frame, text=title)

    canvas = FigureCanvasTkAgg(figure, master=frame)
    canvas.draw()

    toolbar = NavigationToolbar2Tk(canvas, frame)
    toolbar.update()
    toolbar.pack(side=tk.TOP, fill=tk.X)
    canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)


def main():
    df = load_data()

    root = tk.Tk()
    root.title("Tema Python - Problema 2 (Popescu Constantin-Denis, X=15, Y=7)")
    root.geometry("960x620")

    notebook = ttk.Notebook(root)
    notebook.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

    add_chart_tab(notebook, "1. Toate valorile", create_all_values_figure(df))
    add_chart_tab(notebook, f"2. Primele {X} valori", create_first_x_figure(df, X))
    add_chart_tab(notebook, f"3. Ultimele {Y} valori", create_last_y_figure(df, Y))

    root.mainloop()


if __name__ == "__main__":
    main()
