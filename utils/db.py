import sqlite3

con = sqlite3.connect("data.db")

def exec_query (query: str) -> sqlite3.Cursor:
    return con.execute(query)

def exec_write_query (query: str) -> None:
    con.execute(query)
    con.commit()
    return