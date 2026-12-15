import hashlib
from typing import Literal

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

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


class TextInput(BaseModel):
    text: str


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

        <form id="checksum-form">
            <label for="checksum-text">Texto para calcular SHA-256:</label>
            <input id="checksum-text" name="text" type="text" required>
            <button type="submit">Generar checksum</button>
        </form>
        <p id="checksum-result" aria-live="polite"></p>

        <script>
            document.getElementById("checksum-form").addEventListener("submit", async (event) => {{
                event.preventDefault();
                const result = document.getElementById("checksum-result");
                result.textContent = "Calculando...";

                try {{
                    const response = await fetch("/checksum", {{
                        method: "POST",
                        headers: {{ "Content-Type": "application/json" }},
                        body: JSON.stringify({{ text: document.getElementById("checksum-text").value }})
                    }});
                    const data = await response.json();
                    if (!response.ok) {{
                        throw new Error(data.detail || "No se pudo calcular el checksum.");
                    }}
                    result.textContent = data.checksum;
                }} catch (error) {{
                    result.textContent = "Error: " + error.message;
                }}
            }});
        </script>
    </body>
    </html>
    """


@app.post("/checksum")
def generate_checksum(payload: TextInput):
    checksum = hashlib.sha256(payload.text.encode("utf-8")).hexdigest()
    return {"checksum": checksum}
