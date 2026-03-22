# GeoJSON to PostGIS SQL Generator

This project is a command-line tool designed to analyze a GeoJSON file and generate a PostGIS-compatible `CREATE TABLE` SQL statement.

## Project Overview

- **Purpose:** Automate the creation of PostGIS tables from GeoJSON data.
- **Technologies:** Python, PostGIS (PostgreSQL extension for GIS).
- **Architecture:** A single-file CLI (`main.py`) that handles argument parsing, GeoJSON analysis, and SQL generation.

## Key Files

- `main.py`: Core logic for parsing GeoJSON and generating the `CREATE TABLE` statement.
- `test_main.py`: Unit tests using the standard `unittest` framework to verify SQL generation logic.
- `Khatib.geojson`: A large sample GeoJSON file used for testing and validation.

## Building and Running

### Prerequisites
- Python 3.x
- (Optional) `pytest` for advanced testing (though `unittest` is the primary framework).

### Running the Tool
To generate SQL for a GeoJSON file:
```bash
python main.py --input path/to/your.geojson --table your_table_name --schema your_schema_name --pk your_pk_property --geom-col your_geom_column
```

### Running Tests
To run the project's tests:
```bash
python test_main.py
```
or
```bash
python -m unittest test_main.py
```

## Development Conventions

- **CLI Implementation:** Uses the standard `argparse` library.
- **Testing:** Prefers the `unittest` module for test cases to avoid environment-specific issues (e.g., `pytest` plugin conflicts).
- **Type Inference:** SQL data types (e.g., `BOOLEAN`, `INTEGER`, `DOUBLE PRECISION`, `JSONB`, `TEXT`) are inferred from the values in the first feature's properties.
- **Geometry Support:** Automatically identifies the geometry type and uses SRID 4326 for the geometry column.
- **SQL Identifiers:** All table and column names in the generated SQL are double-quoted to ensure compatibility with reserved keywords or special characters.
