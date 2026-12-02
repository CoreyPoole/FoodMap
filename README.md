# FoodMap

**Food access, understood through public data.**

FoodMap is an interactive research platform for examining economic, geographic and transportation barriers to healthy food. It combines demographic estimates, SNAP retailer locations and transit stops into a structured database, with a browser-based interface for analysis and data management.

Developed by **Alexis Roel and Corey Poole**.

## Overview

The initial study focuses on Bexar, Comal and Guadalupe counties in the San Antonio region. Our goal is to establish a reproducible data and analysis pipeline that can eventually support research across Texas, particularly in rural and underserved communities.

### Verified import snapshot

| Dataset | Records |
| --- | ---: |
| Census tract areas | 446 |
| Retailer types | 6 |
| SNAP retailers | 1,527 |
| Transit stops | 6,093 |
| Retailer–transit relationships | 72,681 |
| USDA reference records | 449 |

The November 25, 2026 macOS import produced a 4.5 MB database. The project passed 34 automated tests in 2.90 seconds on that run. These figures describe the recorded import snapshot, not a live count.

## Getting started

Python 3.11 or 3.12 is recommended.

```bash
git clone https://github.com/CoreyPoole/FoodMap.git
cd FoodMap
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Real-world data

Review [VIA's developer license](https://www.viainfo.net/developers-license-agreement/). If you accept its terms, import the datasets once:

```bash
python import_real_data.py --accept-via-terms
```

Launch the application:

```bash
FOODMAP_DB="$PWD/foodmap_real.db" python -m streamlit run app.py
```

Open [localhost:8501](http://localhost:8501) in your browser. Stop the server with Ctrl+C.

The importer downloads official datasets into raw_data/, writes processed CSVs to real_data/, and creates foodmap_real.db plus a provenance manifest. No Census API key is required. Cached downloads are reused. An existing database is not overwritten. If a source download is unavailable, obtain the corresponding official file listed in import_real_data.py and place it in raw_data/ with the expected filename.

### Offline demonstration

After installing dependencies, you can launch the synthetic demonstration without external datasets:

```bash
python -m streamlit run app.py
```

The sample database is generated on first launch. Synthetic records are clearly labeled and must not be used as real-world findings.

## Features

| Analysis | Purpose |
| --- | --- |
| Food-desert candidates | Screen for low income and low likely fresh-retailer density |
| Transportation gaps | Find high no-vehicle rates without a qualifying store near transit |
| SNAP near transit | Locate SNAP retailers near stops, with optional area ZIP filtering |
| Retailer mix | Compare county retailer composition |
| Access-gap ranking | Rank areas with a configurable multi-factor score |
| Maps and charts | Visualize retailer locations, screening candidates and scores |
| Data management | Create, read, update and delete stores and areas |

All five analytical queries support user-defined parameters, readable SQL and CSV export. The interface validates data changes and recalculates store–stop links after store edits.

## Architecture

```mermaid
flowchart LR
    A[Public datasets] --> B[Python import and validation]
    B --> C[(SQLite)]
    C --> D[Parameterized SQL]
    D --> E[Streamlit interface]
```

The database contains five relational tables: Areas, StoreTypes, Stores, TransitStops and StoreStopAccess. The final table resolves the many-to-many store–transit relationship. Foreign keys and validation constraints preserve integrity. See [database design and methodology](project_design.md) for the ER diagram and scoring model.

| Path | Responsibility |
| --- | --- |
| app.py and pages/ | Application interface |
| ui.py | Shared layout and presentation helpers |
| schema.sql and db.py | Relational schema and connections |
| crud.py | Validated record management |
| queries.py | Analytical SQL |
| import_real_data.py | Public-source ingestion |
| load_data.py and geo.py | Database construction and distance estimates |
| generate_sample_data.py | Reproducible synthetic data |
| tests/ | Automated verification |

## Data sources and interpretation

The application uses the 2020–2024 ACS five-year estimates, Census geographic boundaries, historical SNAP retailer authorizations, VIA GTFS transit stops and USDA SRAM reference data. See the [source register](data_sources.md) for citations, definitions and limitations.

FoodMap is a screening tool, not an official food-desert classification system. Retailer coverage is limited to SNAP-authorized stores in the imported snapshot. Fresh-produce availability is inferred from retailer categories, ZIP codes approximate tract locations, and walking distances are estimated rather than routed. Source dates differ. Local record edits can change results. Raw downloads and generated databases are not distributed in this repository.

## Testing

```bash
python -m pytest -q
```

Tests cover queries, CRUD, integrity, source-import formats and Streamlit page startup. GitHub Actions runs the automated suite. The recorded November 25 test result predates subsequent presentation-layer changes.

To reset the **synthetic database only**, replacing its existing edits:

```bash
python load_data.py --regenerate
```

## Contributors

Both team members shared research, implementation, database design, testing and documentation equally. Alexis Roel focused on research, source selection and data cleaning. Corey Poole focused on application development, integration, testing and presentation.
