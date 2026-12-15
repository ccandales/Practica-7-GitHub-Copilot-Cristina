from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from typing import Literal

app = FastAPI()

Language = Literal["es", "en", "fr", "de", "it", "pt"]

welcome_messages = {
    "es": "¡Bienvenida, Cristina Candales Hermida!",
    "en": "Welcome, Cristina Candales Hermida!",
    "fr": "Bienvenue, Cristina Candales Hermida!",
    "de": "Willkommen, Cristina Candales Hermida!",
    "it": "Benvenuta, Cristina Candales Hermida!",
    "pt": "Bem-vinda, Cristina Candales Hermida!",
}


@app.get("/", response_class=HTMLResponse)
def welcome(language: Language = "es"):
    message = welcome_messages[language]

    return f"""
    <!DOCTYPE html>
    <html lang="{language}">
    <head>
        <meta charset="UTF-8">
        <title>Welcome</title>
    </head>
    <body>
        <h1>{message}</h1>

        <form action="/" method="get">
            <label for="language">Idioma / Language:</label>
            <select id="language" name="language">
                <option value="es" {"selected" if language == "es" else ""}>Español</option>
                <option value="en" {"selected" if language == "en" else ""}>English</option>
                <option value="fr" {"selected" if language == "fr" else ""}>Français</option>
                <option value="de" {"selected" if language == "de" else ""}>Deutsch</option>
                <option value="it" {"selected" if language == "it" else ""}>Italiano</option>
                <option value="pt" {"selected" if language == "pt" else ""}>Português</option>
            </select>

            <button type="submit">Cambiar / Change</button>
        </form>
    </body>
    </html>
    """
