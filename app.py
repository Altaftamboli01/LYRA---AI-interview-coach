
import os

from flask import Flask
from werkzeug.middleware.proxy_fix import ProxyFix

from backend.admin import admin_bp
from backend.auth import auth_bp, oauth
from backend.routes import main_bp
from backend.pdf_export import pdf_bp
from backend.report import report_bp
from backend.interview import interview_bp
from backend.mock_interview import mock_interview_bp


app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

# Railway reverse proxy configuration
app.wsgi_app = ProxyFix(
    app.wsgi_app,
    x_for=1,
    x_proto=1,
    x_host=1
)

# Application security
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")

app.config.update(
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)

# Initialize Google OAuth
oauth.init_app(app)

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(main_bp)
app.register_blueprint(pdf_bp)
app.register_blueprint(report_bp)
app.register_blueprint(interview_bp)
app.register_blueprint(mock_interview_bp)


if __name__ == "__main__":
    app.run(debug=False)
