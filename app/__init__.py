from flask import Flask
from config import config


def create_app(config_name="default"):
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config.from_object(config[config_name])

    from app.routes.main import main_bp
    from app.routes.historia import historia_bp
    from app.routes.dados import dados_bp
    from app.routes.lojas import lojas_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(historia_bp, url_prefix="/historia")
    app.register_blueprint(dados_bp, url_prefix="/dados")
    app.register_blueprint(lojas_bp, url_prefix="/lojas")

    return app
