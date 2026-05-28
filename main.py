from fastapi import FastAPI, Form
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# collega cartella static
app.mount("/static", StaticFiles(directory="static"), name="static")

# lista allenamenti
allenamenti = []


# apre html
@app.get("/")
def home():
    return FileResponse("static/index.html")


# =========================
# 🔵 REGISTRA ALLENAMENTO
# =========================

# GET
@app.get("/allenamento")
def allenamento_get(nome: str, minuti: int):

    global allenamenti

    # aggiunge dati nella lista
    allenamenti.append({
        "nome": nome,
        "minuti": minuti
    })

    return {"messaggio": "allenamento aggiunto GET"}


# POST
@app.post("/allenamento")
def allenamento_post(nome: str = Form(...), minuti: int = Form(...)):

    global allenamenti

    # aggiunge dati nella lista
    allenamenti.append({
        "nome": nome,
        "minuti": minuti
    })

    return {"messaggio": "allenamento aggiunto POST"}


# =========================
# 🔵 ANALISI ALLENAMENTO
# =========================

# GET
@app.get("/analisi")
def analisi_get():

    # controlla lista vuota
    if len(allenamenti) == 0:
        return {"stato": "nessun dato"}

    # prende ultimo allenamento
    minuti = allenamenti[-1]["minuti"]

    # controlla intensità
    if minuti < 30:
        stato = "leggero"

    elif minuti <= 60:
        stato = "medio"

    else:
        stato = "intenso"

    return {"stato": stato}


# POST
@app.post("/analisi")
def analisi_post():

    if len(allenamenti) == 0:
        return {"stato": "nessun dato"}

    minuti = allenamenti[-1]["minuti"]

    if minuti < 30:
        stato = "leggero"

    elif minuti <= 60:
        stato = "medio"

    else:
        stato = "intenso"

    return {"stato": stato}


# =========================
# 🔵 ATLETI ATTIVI
# =========================

# GET
@app.get("/attivi")
def attivi_get():

    # lista risultati
    risultati = []

    # controlla tutti gli allenamenti
    for a in allenamenti:

        # prende solo quelli >= 60
        if a["minuti"] >= 60:
            risultati.append(a)

    return risultati


# POST
@app.post("/attivi")
def attivi_post():

    risultati = []

    for a in allenamenti:

        if a["minuti"] >= 60:
            risultati.append(a)

    return risultati