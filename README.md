# GeoJSON to PostGIS SQL Generator

A Python-based command-line tool that analyzes a GeoJSON file and generates a PostGIS-compatible `CREATE TABLE` SQL statement. It automatically infers data types from the GeoJSON properties and handles geometry column definitions.

## Features

- **Automatic Type Inference:** Maps GeoJSON property types to SQL types (`BOOLEAN`, `INTEGER`, `DOUBLE PRECISION`, `JSONB`, `TEXT`).
- **Geometry Support:** Detects geometry types (e.g., `POINT`, `POLYGON`, `MULTIPOLYGON`) and defaults to SRID 4326.
- **Customizable Mapping:** Allows renaming GeoJSON properties to specific SQL column names.
- **Primary Key Selection:** Specify a GeoJSON property to be used as the table's Primary Key.
- **Schema & Table Control:** Define the target schema and table name for the generated SQL.
- **Safe Identifiers:** All table and column names are double-quoted in the generated SQL to prevent conflicts with reserved keywords.

## Prerequisites

- Python 3.x

## Installation

No installation is required beyond having Python installed. Simply clone the repository and run the script.

```bash
git clone <repository-url>
cd geojson-postgis
```

## Usage

Run the `main.py` script with the required arguments to generate the SQL statement.

### Basic Example

```bash
python main.py --input data.geojson --table my_table
```

### Advanced Example

Generate SQL with a custom schema, specific primary key, and property mapping:

```bash
python main.py --input Khatib.geojson \
               --schema public \
               --table khatib_table \
               --pk "@id" \
               --geom-col geom \
               --mapping '{"addr:street": "street_name", "addr:city": "city"}'
```

### Command-Line Arguments

| Argument | Requirement | Description |
| :--- | :--- | :--- |
| `--input` | **Required** | Path to the GeoJSON file. |
| `--table` | **Required** | Name of the target SQL table. |
| `--schema` | Optional | Target database schema (defaults to `public`). |
| `--pk` | Optional | GeoJSON property name to use as the Primary Key. |
| `--geom-col`| Optional | Name of the geometry column (defaults to `geom`). |
| `--mapping` | Optional | A JSON string mapping GeoJSON properties to column names. |

## Testing

The project uses the standard `unittest` framework. To run the tests:

```bash
python test_main.py
```

Alternatively, you can use:

```bash
python -m unittest test_main.py
```

## Development Conventions

- **CLI:** Built using the standard `argparse` library.
- **Logic:** Types are inferred from the first feature in the GeoJSON file.
- **Geometry:** Assumes SRID 4326, which is standard for GeoJSON.
