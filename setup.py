import sqlite3

con = sqlite3.connect("data.db")

con.execute("CREATE TABLE habits (id, name, periodicity, created_at)")
con.execute("CREATE TABLE activity (id, habit_id, time_executed, notes)")