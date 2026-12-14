# Development & Testing

## Requirements

- Python 3.14.3
- Visual Studio Code
- Git
- Ollama (voor toekomstige lokale AI-functionaliteit)

## Backend testen

1. Open de projectmap in VS Code.
2. Open de terminal.
3. Navigeer naar de backend:

   ```powershell
   cd backend
   ```

4. Activeer de Python virtual environment:

   ```powershell
   ..\.venv\Scripts\Activate.ps1
   ```

5. Start de FastAPI-server:

   ```powershell
   python -m uvicorn app.main:app --reload
   ```

6. Open de volgende URL's in je browser:

   - API: http://127.0.0.1:8000
   - Swagger UI: http://127.0.0.1:8000/docs
   - ReDoc: http://127.0.0.1:8000/redoc

De optie `--reload` zorgt ervoor dat de backend automatisch herstart wanneer je Python-code wijzigt.

## Frontend testen

De frontend bestaat uit gewone HTML, CSS en JavaScript.

1. Open een tweede terminal in VS Code.
2. Navigeer naar de frontend:

   ```powershell
   cd frontend
   ```

3. Start een lokale webserver:

   ```powershell
   python -m http.server 5500
   ```

4. Open de frontend in je browser:

   http://127.0.0.1:5500

De webserver zorgt ervoor dat de frontend lokaal beschikbaar is.

## Development workflow

Tijdens het ontwikkelen gebruik je twee terminals:

| Terminal | Doel | Adres |
|---|---|---|
| Terminal 1 | FastAPI backend | http://127.0.0.1:8000 |
| Terminal 2 | Frontend | http://127.0.0.1:5500 |

Stop een server met `Ctrl + C`.

## API testen

FastAPI voorziet automatisch interactieve API-documentatie.

Open:

http://127.0.0.1:8000/docs

Hier kun je API-endpoints bekijken en rechtstreeks testen zonder extra software.

---

# Current Development Status

## Backend

De basisstructuur van de FastAPI-backend is opgezet.

Gebruikte technologieën:

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

### Database

De lokale SQLite-database bevindt zich in:

```text
database/knex_buddy.db
```

De database bevat momenteel drie modellen:

- **Part:** opgeslagen K'NEX-onderdelen en hun eigenschappen.
- **Build:** opgeslagen achtbaanontwerpen.
- **BuildStep:** afzonderlijke bouwstappen met instructies en voortgang.

### Onderdelenbeheer

De onderdelen worden ingelezen vanuit een CSV-bestand:

```text
data/test_parts.csv
```

Het importscript controleert de gegevens en voegt nieuwe onderdelen toe of werkt bestaande onderdelen bij.

Import uitvoeren vanuit de backendmap:

```powershell
python -m app.import_parts
```

Beschikbare API-endpoints:

| Methode | Endpoint | Functionaliteit |
|---|---|---|
| GET | `/api/parts/` | Alle onderdelen ophalen |
| GET | `/api/parts/{part_id}` | Eén onderdeel ophalen |
| GET | `/api/parts/?category=connector` | Onderdelen filteren op categorie |
| GET | `/api/parts/summary` | Overzicht van de onderdeleninventaris |

### Achtbaanontwerpen

Het opslaan en ophalen van achtbaanontwerpen is geïmplementeerd.

Beschikbare API-endpoints:

| Methode | Endpoint | Functionaliteit |
|---|---|---|
| POST | `/api/builds/` | Nieuw achtbaanontwerp opslaan |
| GET | `/api/builds/` | Alle opgeslagen ontwerpen ophalen |
| GET | `/api/builds/{build_id}` | Eén ontwerp inclusief bouwstappen ophalen |
| PATCH | `/api/builds/{build_id}/steps/{step_id}` | Voortgang van een bouwstap aanpassen |

De bouwvoortgang wordt opgeslagen in de database. Een bouwstap kan als voltooid of opnieuw als niet-voltooid worden gemarkeerd.

De status van een achtbaan wordt automatisch bijgewerkt:

- `draft`: geen enkele bouwstap voltooid.
- `in_progress`: minstens één bouwstap voltooid.
- `completed`: alle bouwstappen voltooid.

## Huidige stand van het project

**Gerealiseerd:**
- Backendstructuur en FastAPI-server.
- SQLite-database en SQLAlchemy-modellen.
- CSV-import van K'NEX-onderdelen.
- API voor het ophalen en filteren van onderdelen.
- Opslaan en ophalen van achtbaanontwerpen.
- Opslaan en ophalen van afzonderlijke bouwstappen.
- Voortgang van bouwstappen bijhouden.
- Automatische statusupdate van achtbaanontwerpen.
- Alle huidige API-functionaliteiten handmatig getest via Swagger.

**Nog te realiseren:**
- AI-integratie via Ollama.
- Verwerken van K'NEX-handleidingen en documentatie.
- RAG-functionaliteit voor het ophalen van relevante bouwinformatie.
- Genereren van fysiek haalbare achtbaanontwerpen op basis van de beschikbare onderdelen.
- Genereren van stapsgewijze bouwinstructies en blueprints.
- Frontend voor inventarisbeheer en het genereren en opvolgen van achtbaanontwerpen.