from flask import Blueprint, render_template
from app.data.historia import get_historia

historia_bp = Blueprint("historia", __name__)


@historia_bp.route("/")
def index():
    historia = get_historia()
    return render_template("historia.html", historia=historia)
