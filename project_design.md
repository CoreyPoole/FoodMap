# FoodMap — database design and methodology

Alexis Roel and Corey Poole

## Purpose

FoodMap uses a relational database to examine geographic, transportation and economic barriers to affordable healthy food. The results support screening for potential store, pantry or transit interventions rather than making causal claims.

## Entity-relationship model

```mermaid
erDiagram
    Areas ||--o{ Stores : contains
    Areas ||--o{ TransitStops : contains
    StoreTypes ||--o{ Stores : classifies
    Stores ||--o{ StoreStopAccess : has
    TransitStops ||--o{ StoreStopAccess : has
```

Areas: area_id PK; zip_code, county, population, median_income, poverty_rate, pct_households_no_vehicle.
StoreTypes: type_id PK; type_name UNIQUE; sells_fresh_produce.
Stores: store_id PK; name, address, latitude, longitude, accepts_snap; area_id FK; type_id FK.
TransitStops: stop_id PK; stop_name, latitude, longitude; area_id FK.
StoreStopAccess: store_id FK, stop_id FK (composite PK); walk_distance_m.

Each table stores one type of entity or relationship. In the intended model, nonkey attributes depend on the whole key, not another nonkey attribute. Store type information is stored once, and walking distance depends on both store and stop. Area ZIP is not a unique key. The bridge resolves the many-to-many relationship. Foreign keys and checks enforce referential integrity and valid numeric ranges.

## Requirements and verification

| Feature | Implementation | Verification |
|---|---|---|
| Five tables and relationships | schema.sql | schema / foreign key checks |
| Stores and Areas CRUD | crud.py, Manage Data | automated CRUD and validation tests |
| Q1: low income and low fresh-store density | Query 1 | expected fixture results |
| Q2: high no-vehicle rate and no walkable produce store | Query 2 | expected fixture results |
| Q3: SNAP stores near transit by ZIP | Query 3 | expected fixture and injection tests |
| Q4: county store mix | Query 4 | expected fixture results |
| Q5: top N gap scores | Query 5 | expected fixture results |
| Visual analysis | Map & Charts | Automated Streamlit page smoke tests passed |
| Public-source ingestion | import_real_data.py | Offline regression tests and live import passed |

Local verification on macOS, November 25, 2026: 34 automated tests passed in 2.90 seconds; real-source database generated and Streamlit started. This result describes the November 25 verification snapshot.

## Analytical interpretation

- Query 1 retains census tracts with zero qualifying retailers through a left join; retailer density is normalized per 10,000 residents.
- Query 2 identifies high no-vehicle tracts without a qualifying retailer in the tract near transit; it does not establish that residents cannot travel to another tract.
- Query 3 returns the nearest qualifying transit stop for each SNAP retailer; the ZIP filter refers to the area rather than the store's mailing address.
- Query 4 compares proportions among retailers, not all food businesses. The supermarket and likely fresh-produce categories overlap.
- Query 5 ranks areas using a screening score, not a measured probability of food insecurity.

## Access-gap score

Default score = 0.4 × poverty percentage + 0.3 × households without vehicles percentage + 0.3 × 100 × max(0, 1 − fresh stores per 10,000 / 4). Higher scores indicate larger estimated gaps. Weights and reference density can be changed. A score is not an official food-desert designation.

## Application walkthrough

1. Start the app and identify the data mode.
2. Browse the five tables. Create an area, add a store, edit its coordinates (walking links recalculate), delete the store and the now-unreferenced area.
3. Run all five analytical queries with their default inputs; adjust at least one parameter and inspect the SQL expander.
4. Show the store map, food-desert candidate map and access-gap bar chart.
5. Explain source dates, proxy fresh-produce classification, approximate walking distance and the ZIP geography limitation.
6. Run the test suite and show the result. Use real-data mode for real-world conclusions; never present synthetic output as actual findings.
