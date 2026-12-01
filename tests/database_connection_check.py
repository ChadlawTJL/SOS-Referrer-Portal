from database import get_db_connection

#testing database connection, 
def test_database_connection():
    conn = get_db_connection()

    assert conn is not None


    conn.close()

    ## Check which tables exist
def prove_database_table():
    conn = get_db_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT table_schema, table_name
                FROM information_schema.tables
                WHERE table_type = 'BASE TABLE'
                  AND table_schema NOT IN ('pg_catalog', 'information_schema')
                  AND left(table_schema, 3) <> 'pg_'
                ORDER BY table_schema, table_name;
            """)

            tables = cursor.fetchall()

        if tables:
            print("Tables visible to this database user:")
            for schema, table in tables:
                print(f"  {schema}.{table}")
        else:
            print("No tables found. Check that the migrations have been run.")

    finally:
        conn.close()

if __name__ == "__main__":
    test_database_connection()
    prove_database_table()
