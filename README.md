# Benzino

Un'API leggera e ad alte prestazioni sviluppata con FastAPI per la ricerca e la localizzazione di distributori di carburante in Italia. Utilizza i dati ufficiali del MIMIT (Ministero delle Imprese e del Made in Italy) e un albero di ricerca spaziale BallTree (`scikit-learn`) con metrica di Haversine per individuare rapidamente le stazioni più vicine o più economiche entro un dato raggio.

---

## Funzionalità principali

* **Dati ufficiali MIMIT in memoria:** Scarica e unisce automaticamente in memoria i dataset giornalieri `anagrafica_impianti_attivi.csv` e `prezzo_alle_8.csv` senza bisogno di database esterni o file locali persistenti.
* **Ricerca geospaziale veloce:** Indicizza tutte le coordinate in radianti tramite `BallTree` (`metric='haversine'`) per query radiali estremamente rapide.
* **Due modalità di localizzazione:**
  * `POST /nlocate` – Restituisce le stazioni di servizio **più vicine** ordinate per distanza entro il raggio specificato.
  * `POST /clocate` – Filtra le stazioni nel raggio per tipo di carburante e le ordina per **prezzo più basso**.
* **Aggiornamento automatico con `lifespan`:**
  * Caricamento iniziale automatico all'avvio del server (`load_data()`).
  * **Refresh asincrono ogni 24 ore** in background tramite `asyncio`, senza bloccare le richieste in ingresso.
  * Arresto pulito (*graceful shutdown*) del task in background alla chiusura dell'applicazione.

---

## Struttura del progetto

```text
benzino/
├── main.py              # Entry point FastAPI, lifespan e definizione degli endpoint
├── schemas.py           # Modelli Pydantic (GeoData)
└── services/
    ├── data_loader.py   # Download CSV MIMIT, parsing con pandas e costruzione del BallTree
    └── query.py         # Logica di ricerca spaziale (nlocate_stations, clocate_stations)
```

---

## Prerequisiti e dipendenze

* **Python 3.9+**
* `fastapi`
* `uvicorn` (server ASGI)
* `numpy`
* `pandas`
* `scikit-learn` (per `BallTree`)

---

## Installazione e avvio

1. **Clona il repository:**
   ```bash
   git clone https://github.com/danielecll/benzino.git
   cd benzino
   ```

2. **Installa le dipendenze:**
   ```bash
   pip install fastapi uvicorn numpy pandas scikit-learn
   ```
   *(Oppure `pip install -r requirements.txt` se presente nel repository).*

3. **Avvia il server:**
   ```bash
   uvicorn main:app --reload
   ```

4. **Esplora la documentazione interattiva:**
   Una volta avviato (dopo il caricamento iniziale dei dati), visita `http://127.0.0.1:8000/docs` per testare gli endpoint tramite Swagger UI.

---

## Utilizzo degli Endpoint

### `POST /nlocate`
Trova i distributori **più vicini** alle coordinate fornite entro il raggio indicato (in km).

**Esempio di payload (`GeoData`):**
```json
{
  "lat": 41.9028,
  "lon": 12.4964,
  "radius": 5
}
```

### `POST /clocate`
Trova i distributori entro il raggio indicato che dispongono del carburante richiesto, ordinati dal **meno caro al più caro**.

**Esempio di payload (`GeoData`):**
```json
{
  "lat": 41.9028,
  "lon": 12.4964,
  "radius": 5,
  "fuel": "Benzina"
}
```

**Esempio di struttura di un elemento restituito:**
```json
{
  "address": "Via Roma 1 ROMA",
  "name": "Eni",
  "lat": 41.9031,
  "lon": 12.4950,
  "Benzina": 1.799,
  "Gasolio": 1.699,
  "Self": 1
}
```

---

## Fonte Dati

I dati sui prezzi e sull'anagrafica degli impianti sono forniti dagli Open Data del **Ministero delle Imprese e del Made in Italy (MIMIT)**:
* Anagrafica impianti: `anagrafica_impianti_attivi.csv`
* Prezzi giornalieri: `prezzo_alle_8.csv`

---

## Licenza

Distribuito sotto licenza **MIT**.
