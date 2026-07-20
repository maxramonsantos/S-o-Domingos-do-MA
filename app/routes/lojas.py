from flask import Blueprint, render_template
from app.data.lojas import get_lojas, get_categorias

lojas_bp = Blueprint("lojas", __name__)


@lojas_bp.route("/")
def index():
    lojas = get_lojas()
    categorias = get_categorias()
    return render_template("lojas.html", lojas=lojas, categorias=categorias)
