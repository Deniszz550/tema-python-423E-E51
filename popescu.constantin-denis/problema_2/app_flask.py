import base64
import io

import matplotlib
matplotlib.use("Agg")  # randare fara fereastra, pentru server web
import matplotlib.pyplot as plt
from flask import Flask, render_template

import grafice

app = Flask(__name__)


def fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight")
    plt.close(fig)
    return base64.b64encode(buf.getvalue()).decode("ascii")


@app.route("/")
def index():
    df = grafice.load_data()
    imagini = [
        ("Toate valorile", fig_to_base64(grafice.plot_toate(df))),
        (f"Primele {grafice.X} valori", fig_to_base64(grafice.plot_primele(df))),
        (f"Ultimele {grafice.Y} valori", fig_to_base64(grafice.plot_ultimele(df))),
    ]
    return render_template("index.html", imagini=imagini)


if __name__ == "__main__":
    app.run(debug=True)
