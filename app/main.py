from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Город Суши")

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <body style="font-family: Arial; text-align: center; padding-top: 100px;">
            <h1>Город Суши 🍣</h1>
            <p>Скоро здесь появится меню!</p>
        </body>
    </html>
    """