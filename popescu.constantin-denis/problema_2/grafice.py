from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

X = len("Constantin-Denis")   # 16 -> X % 6 == 4
Y = len("Popescu")            # 7

# Tabelul din enunt pentru X % 6 == 4: oranj, albastru, punct
COLORS = ["orange", "blue"]
MARKER = "."

CSV_PATH = Path(__file__).with_name("data.csv")


def load_data(path=CSV_PATH):
    return pd.read_csv(path)


def plot_toate(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    df.plot(ax=ax)  # toate coloanele: Durata, Puls, MaxPuls, Calorii
    ax.set_title("Toate valorile din data.csv")
    ax.set_xlabel("Index rand")
    ax.grid(True)
    return fig


def plot_primele(df, n=X):
    fig, ax = plt.subplots(figsize=(10, 5))
    df[["Durata", "Puls", "Calorii"]].head(n).plot(ax=ax, marker="o")
    ax.set_title(f"Primele {n} valori (Durata, Puls, Calorii)")
    ax.set_xlabel("Index rand")
    ax.grid(True)
    return fig


def plot_ultimele(df, n=Y):
    fig, ax = plt.subplots(figsize=(10, 5))
    df[["Durata", "Puls"]].tail(n).plot(ax=ax, color=COLORS, marker=MARKER, markersize=10)
    ax.set_title(f"Ultimele {n} valori (Durata, Puls)")
    ax.set_xlabel("Index rand")
    ax.grid(True)
    return fig


if __name__ == "__main__":
    df = load_data()
    plot_toate(df)
    plot_primele(df)
    plot_ultimele(df)
    plt.show()
