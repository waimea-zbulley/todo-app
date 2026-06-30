#============================================================================
# Database schema and seed data configuration
#============================================================================


#----------------------------------------------------------------------------
# Table definitions
#----------------------------------------------------------------------------
# Define your tables with a name, a schema and optional seed/sample data,
# using this format, and then add the tables to the Table Registry below:
#
# class TableName:
#     NAME      = "name"
#     SCHEMA    = "CREATE TABLE name (...)"
#     SEED_DATA = "INSERT INTO name (...)" or None
#----------------------------------------------------------------------------

class ItemsTable:

    NAME = "items"

    SCHEMA = """
        CREATE TABLE items (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            priority    INTEGER NOT NULL DEFAULT 3,
            complete    INTEGER NOT NULL DEFAULT 0
        )
    """

    SEED_DATA = """
        INSERT INTO items (name, priority, complete)
        VALUES
            ("Eat a plum", 5, 1),
            ("Mark 200DTD tests", 1, 0),
            ("File a lawsuit against Nintendo", 4, 0)
    """

# Add more table classes here...



#----------------------------------------------------------------------------
# Table registry
#----------------------------------------------------------------------------
# Register all of your tables by adding them to the TABLES list here:
#
# TABLES = [
#     Table1,
#     Table2,
#     etc.
# ]
#
# Note: The table order is important - Create the tables that have
#       foreign keys AFTER the tables they link to have been created
#----------------------------------------------------------------------------

TABLES = [
    ItemsTable,
    # Add more tables here...
]

