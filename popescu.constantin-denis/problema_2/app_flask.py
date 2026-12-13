import os
import io
import base64
import pandas as pd
from flask import Flask, render_template_string
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg

# X = 16 (X % 6 = 4 -> oranj, albastru, marker punct '.'), Y = 7
X = 16
Y = 7

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ro">
<head>
    <meta charset="UTF-8">
    <title>Problema 2 - Flask</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f2f2f2; margin: 20px; }
        .wrap { max-width: 960px; margin: auto; }
        .box { background: white; padding: 16px; margin-bottom: 18px; border-radius: 6px; }
        img { width: 100%; height: auto; }
    </style>
</head>
<body>
    <div class="wrap">
        <div class="box">
            <h2>Problema 2 - Grafice data.csv (Popescu Constantin-Denis, 423E, E51)</h2>
            <p>Parametri: X = {{ x }} (X % 6 = 4), Y = {{ y }}</p>
        </div>
        <div class="box">
            <h3>1. Toate valorile (Durata, Puls, MaxPuls, Calorii)</h3>
            <img src="data:image/png;base64,{{ g1 }}">
        </div>
        <div class="box">
            <h3>2. Primele {{ x }} valori (Durata, Puls, Calorii)</h3>
            <img src="data:image/png;base64,{{ g2 }}">
        </div>
        <div class="box">
            <h3>3. Ultimele {{ y }} valori (Durata - oranj, Puls - albastru, marker .)</h3>
            <img src="data:image/png;base64,{{ g3 }}">
        </div>
    </div>
</body>
</html>
"""


def citeste_csv():
    cale = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.csv")
    return pd.read_csv(cale)


def fig_to_b64(fig):
    buf = io.BytesIO()
    FigureCanvasAgg(fig).print_png(buf)
    buf.seek(0)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def fa_grafice(df):
    # 1. toate valorile
    fig1 = Figure(figsize=(9, 4.2), dpi=100)
    ax1 = fig1.add_subplot(111)
    df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot(ax=ax1)
    ax1.set_title("Toate valorile")
    ax1.grid(True)
    fig1.tight_layout()

    # 2. primele X valori
    fig2 = Figure(figsize=(9, 4.2), dpi=100)
    ax2 = fig2.add_subplot(111)
    df.head(X)[["Durata", "Puls", "Calorii"]].plot(ax=ax2, marker="o", markersize=4)
    ax2.set_title(f"Primele {X} valori")
    ax2.grid(True)
    fig2.tight_layout()

    # 3. ultimele Y valori (pt X%6==4: oranj, albastru, marker punct '.')
    fig3 = Figure(figsize=(9, 4.2), dpi=100)
    ax3 = fig3.add_subplot(111)
    ultimele = df.tail(Y)
    ax3.plot(ultimele.index, ultimele["Durata"], color="orange", marker=".", markersize=10, label="Durata")
    ax3.plot(ultimele.index, ultimele["Puls"], color="blue", marker=".", markersize=10, label="Puls")
    ax3.set_title(f"Ultimele {Y} valori (Durata si Puls)")
    ax3.grid(True)
    ax3.legend()
    fig3.tight_layout()

    return fig_to_b64(fig1), fig_to_b64(fig2), fig_to_b64(fig3)


@app.route("/")
def index():
    df = citeste_csv()
    g1, g2, g3 = fa_grafice(df)
    return render_template_string(HTML, x=X, y=Y, g1=g1, g2=g2, g3=g3)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
