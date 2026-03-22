import unittest
import os
from main import generate_create_table_sql

class TestGeoJSONPostGIS(unittest.TestCase):
    def test_generate_create_table_sql_khatib(self):
        geojson_path = "Khatib.geojson"
        pk_property = "@id"
        geom_column = "geom"
        property_mapping = {"addr:street": "street_name"}
        schema = "public"
        table = "khatib_table"

        # Ensure file exists
        self.assertTrue(os.path.exists(geojson_path), f"{geojson_path} not found")

        sql = generate_create_table_sql(
            geojson_path, 
            pk_property, 
            geom_column, 
            property_mapping, 
            schema, 
            table
        )

        # Basic assertions
        self.assertIn("CREATE TABLE \"public\".\"khatib_table\"", sql)
        self.assertIn("\"@id\" TEXT PRIMARY KEY", sql)
        self.assertIn("\"street_name\" TEXT", sql)
        # Note: Depending on the first feature in Khatib.geojson, this might be MultiPolygon or Polygon
        # The first feature read earlier was a relation/multipolygon, but GeoJSON 'type' in geometry was Polygon
        self.assertIn("\"geom\" GEOMETRY", sql)
        self.assertIn("4326", sql)
        print(sql)

    def test_generate_create_table_sql_no_mapping(self):
        geojson_path = "Khatib.geojson"
        pk_property = None
        geom_column = "the_geom"
        property_mapping = {}
        schema = "staging"
        table = "khatib_raw"

        sql = generate_create_table_sql(
            geojson_path, 
            pk_property, 
            geom_column, 
            property_mapping, 
            schema, 
            table
        )

        self.assertIn("CREATE TABLE \"staging\".\"khatib_raw\"", sql)
        self.assertIn("\"the_geom\" GEOMETRY", sql)
        self.assertIn("\"addr:street\" TEXT", sql)

if __name__ == "__main__":
    unittest.main()
