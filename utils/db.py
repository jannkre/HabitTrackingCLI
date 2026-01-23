import sqlite3

con = sqlite3.connect("data.db")

def exec_query (query: str) -> sqlite3.Cursor:
    """ Executes a read query against the sqlite3 local database """
    return con.execute(query)

def exec_write_query (query: str) -> None:
    """ Executes a write query against the sqlite3 local database with direct transaction commit after the query """
    con.execute(query)
    con.commit()
    return