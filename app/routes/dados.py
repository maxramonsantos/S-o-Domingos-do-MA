from flask import Blueprint, render_template
from app.data.dados import get_dados

dados_bp = Blueprint("dados", __name__)


@dados_bp.route("/")
def index():
    dados = get_dados()
    return render_template("dados.html", dados=dados)
