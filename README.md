# Aplicación FastAPI: bienvenida y checksum

Aplicación web sencilla creada con FastAPI. Muestra un mensaje personalizado de bienvenida para Cristina Candales Hermida y permite seleccionar uno de estos seis idiomas: español, inglés, francés, alemán, italiano y portugués.

También incluye un generador de checksums SHA-256. Se puede introducir texto en la página web para calcular su hash, o enviar el texto directamente al endpoint `POST /checksum`. El endpoint recibe un objeto JSON con el campo `text` y devuelve el checksum hexadecimal del texto codificado en UTF-8.

## Requisitos e instalación

Se recomienda utilizar un entorno virtual de Python. Instala las dependencias del proyecto con:

```bash
pip install -r requirements.txt
```

## Ejecutar la aplicación

Inicia el servidor de desarrollo con Uvicorn:

```bash
uvicorn main:app --reload
```

Abre <http://127.0.0.1:8000> en el navegador para ver la página de bienvenida.

## Ejecutar las pruebas

Ejecuta las pruebas automatizadas con pytest:

```bash
pytest -v
```

## Ejemplo del endpoint `POST /checksum`

Envía el texto `hola` como JSON:

```bash
curl -X POST http://127.0.0.1:8000/checksum \
  -H "Content-Type: application/json" \
  -d '{"text":"hola"}'
```

Respuesta esperada:

```json
{"checksum":"b221d9dbb083a7f33428d7c2a3c3198ae925614d70210e28716ccaa7cd4ddb79"}
```
