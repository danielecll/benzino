# Benzino

A lightweight, high-performance FastAPI backend for locating gas stations in Italy. It uses official **MIMIT** (Italian Ministry of Enterprises and Made in Italy) Open Data and a BallTree spatial index (`scikit-learn`) with the Haversine metric to quickly find the nearest or cheapest stations within a given radius.

---

## Key Features

* **Official MIMIT Data in Memory:** Automatically downloads and merges the daily `anagrafica_impianti_attivi.csv` and `prezzo_alle_8.csv` datasets in memory, without requiring external databases or persistent local files.
* **Fast Geospatial Search:** Indexes all coordinates in radians using `BallTree` (`metric='haversine'`) for extremely fast radial queries.
* **Two Location Modes:**
  * `POST /nlocate` – Returns the **nearest** gas stations sorted by distance within the specified radius.
  * `POST /clocate` – Filters stations within the radius by fuel type and sorts them by the **lowest price**.
* **Automatic Updates with `lifespan`:**
  * Initial automatic data loading on server startup (`load_data()`).
  * **Asynchronous refresh every 24 hours** in the background via `asyncio`, without blocking incoming requests.
  * Graceful shutdown of the background task when the application stops.

---

## Project Structure

```text
benzino/
├── main.py              # FastAPI entry point, lifespan, and endpoint definitions
├── schemas.py           # Pydantic models (GeoData)
└── services/
    ├── data_loader.py   # MIMIT CSV download, pandas parsing, and BallTree construction
    └── query.py         # Spatial query logic (nlocate_stations, clocate_stations)
```

---

## Prerequisites & Dependencies

* **Python 3.9+**
* `fastapi`
* `uvicorn` (ASGI server)
* `numpy`
* `pandas`
* `scikit-learn` (for `BallTree`)

---

## Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/danielecll/benzino.git
   cd benzino
   ```

2. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn numpy pandas scikit-learn
   ```
   *(Or `pip install -r requirements.txt` if present in the repository).*

3. **Start the server:**
   ```bash
   uvicorn main:app --reload
   ```

4. **Explore the interactive documentation:**
   Once started (after the initial data load), visit `http://127.0.0.1:8000/docs` to test the endpoints via Swagger UI.

---

## API Endpoints

### `POST /nlocate`

Finds the **nearest** gas stations to the provided coordinates within the specified radius (in km).

**Example payload (`GeoData`):**
```json
{
  "lat": 41.9028,
  "lon": 12.4964,
  "radius": 5
}
```

### `POST /clocate`

Finds gas stations within the specified radius that offer the requested fuel type, sorted from **cheapest to most expensive**.

**Example payload (`GeoData`):**
```json
{
  "lat": 41.9028,
  "lon": 12.4964,
  "radius": 5,
  "fuel": "Benzina"
}
```

**Example returned item structure:**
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

## Data Source

Station registry and fuel price data are provided by the Open Data portal of the **Italian Ministry of Enterprises and Made in Italy (MIMIT)**:
* Station registry: `anagrafica_impianti_attivi.csv`
* Daily fuel prices: `prezzo_alle_8.csv`

---

## License

Distributed under the **MIT** License.
