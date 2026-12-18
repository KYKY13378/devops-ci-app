"""HTTP-приложение для проверки CI."""

from flask import Flask, jsonify


def create_app():
    """Создать экземпляр приложения."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Вернуть результат проверки жизнеспособности."""
        return jsonify(status="unhealthy")

    @application.get("/")
    def index():
        """Вернуть информацию о сервисе."""
        return jsonify(service="devops-ci-app", version="1.0.0", status="running")

    return application


app = create_app()
