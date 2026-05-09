from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "API Gestora Govtech nativa"}

@app.get("/editais/search")
def buscar_editais():
    return {
        "editais": [
            {
                "titulo": "Edital demonstrativo",
                "orgao": "FINEP",
                "status": "aberto"
            }
        ]
    }
