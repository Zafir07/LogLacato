"""Os valores de exemplo do .env.example são públicos e não podem valer como segredo."""
import pytest

from app.core import security
from app.core.config import Settings


@pytest.mark.parametrize("secret", ["", "curto", "troque-por-um-segredo-longo-de-pelo-menos-32-caracteres"])
def test_segredo_fraco_ou_de_exemplo_impede_iniciar(monkeypatch, secret):
    monkeypatch.setattr(security, "get_settings", lambda: Settings(jwt_secret=secret))
    with pytest.raises(SystemExit):
        security.check_jwt_secret()


def test_segredo_proprio_e_aceito(monkeypatch):
    monkeypatch.setattr(security, "get_settings", lambda: Settings(jwt_secret="x9" * 24))
    security.check_jwt_secret()
