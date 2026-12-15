import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

WELCOME_MESSAGES = {
    "es": "¡Bienvenida, Cristina Candales Hermida!",
    "en": "Welcome, Cristina Candales Hermida!",
    "fr": "Bienvenue, Cristina Candales Hermida!",
    "de": "Willkommen, Cristina Candales Hermida!",
    "it": "Benvenuta, Cristina Candales Hermida!",
    "pt": "Bem-vinda, Cristina Candales Hermida!",
}

LANGUAGE_LABELS = {
    "es": "Español",
    "en": "English",
    "fr": "Français",
    "de": "Deutsch",
    "it": "Italiano",
    "pt": "Português",
}


@pytest.mark.parametrize(("language", "message"), WELCOME_MESSAGES.items())
def test_welcome_message_in_each_language(language, message):
    response = client.get("/", params={"language": language})

    assert response.status_code == 200
    assert message in response.text


def test_spanish_is_the_default_language():
    response = client.get("/")

    assert response.status_code == 200
    assert WELCOME_MESSAGES["es"] in response.text
    assert '<html lang="es">' in response.text


def test_language_selector_contains_all_six_languages():
    response = client.get("/")

    assert response.status_code == 200
    for code, label in LANGUAGE_LABELS.items():
        assert f'<option value="{code}"' in response.text
        assert f">{label}</option>" in response.text
    assert '<option value="es" selected>Español</option>' in response.text


def test_checksum_for_hola():
    response = client.post("/checksum", json={"text": "hola"})

    assert response.status_code == 200
    assert response.json() == {
        "checksum": "b221d9dbb083a7f33428d7c2a3c3198ae925614d70210e28716ccaa7cd4ddb79"
    }


def test_checksum_requires_text_field():
    response = client.post("/checksum", json={})

    assert response.status_code == 422
