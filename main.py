import argparse
import sys
import json
import os

def infer_sql_type(value):
    if isinstance(value, bool):
        return "BOOLEAN"
    elif isinstance(value, int):
        return "INTEGER"
    elif isinstance(value, float):
        return "DOUBLE PRECISION"
    elif isinstance(value, (dict, list)):
        return "JSONB"
    else:
        return "TEXT"

def generate_create_table_sql(geojson_path, pk_property, geom_column, property_mapping, schema, table):
    if not os.path.exists(geojson_path):
        print(f"Error: File {geojson_path} not found.")
        sys.exit(1)

    with open(geojson_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    if 'features' not in data or not data['features']:
        print("Error: No features found in GeoJSON.")
        sys.exit(1)

    # Analyze first feature to infer types (could be improved by checking more features)
    feature = data['features'][0]
    properties = feature.get('properties', {})
    
    # Identify geometry type from first feature
    geom_type = feature.get('geometry', {}).get('type', 'GEOMETRY').upper()
    # GeoJSON is typically 4326
    srid = 4326

    columns = []
    
    # Process properties
    for prop_name, value in properties.items():
        col_name = property_mapping.get(prop_name, prop_name)
        sql_type = infer_sql_type(value)
        
        col_def = f"\"{col_name}\" {sql_type}"
        if prop_name == pk_property:
            col_def += " PRIMARY KEY"
        
        columns.append(col_def)

    # Add geometry column
    columns.append(f"\"{geom_column}\" GEOMETRY({geom_type}, {srid})")

    sql = f"CREATE TABLE \"{schema}\".\"{table}\" (\n    "
    sql += ",\n    ".join(columns)
    sql += "\n);"
    
    return sql

def main():
    parser = argparse.ArgumentParser(description="Load GeoJSON into PostGIS.")
    
    # GeoJSON file path
    parser.add_argument(
        "--input", 
        required=True, 
        help="Path to the GeoJSON file."
    )
    
    # PostGIS Settings
    parser.add_argument("--schema", default="public", help="Target schema.")
    parser.add_argument("--table", required=True, help="Target table name.")
    
    # Analysis Settings
    parser.add_argument("--pk", help="Property to use as Primary Key.")
    parser.add_argument("--geom-col", default="geom", help="Name of the geometry column.")
    parser.add_argument(
        "--mapping", 
        help="JSON string mapping GeoJSON properties to column names (e.g. '{\"old\": \"new\"}')."
    )

    # Credentials (kept for future use)
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", type=int, default=5432)
    parser.add_argument("--dbname")
    parser.add_argument("--user")
    parser.add_argument("--password")

    args = parser.parse_args()

    # Parse mapping if provided
    property_mapping = {}
    if args.mapping:
        try:
            property_mapping = json.loads(args.mapping)
        except json.JSONDecodeError:
            print("Error: Invalid JSON in --mapping.")
            sys.exit(1)

    sql = generate_create_table_sql(
        args.input, 
        args.pk, 
        args.geom_col, 
        property_mapping, 
        args.schema, 
        args.table
    )

    print("-- Generated SQL --")
    print(sql)

if __name__ == "__main__":
    main()
