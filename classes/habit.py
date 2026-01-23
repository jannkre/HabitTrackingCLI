from uuid import uuid4
from utils.db import exec_query, exec_write_query


class Habit:

    id: str|None
    name: str|None
    periodicity: str|None
    created_at: str

    def __init__(self, id=None, name=None, periodicity=None, created_at=None) -> None:
        self.id = id
        self.name = name
        self.periodicity = periodicity
        self.created_at = created_at
        pass

    def create (self) -> bool:
        exec_write_query("INSERT INTO habits (id, name, periodicity) VALUES ('" + self.id + "', '" + self.name + "', '" + self.periodicity + "')")
        return True
    
    def update (self) -> bool:
        exec_write_query("UPDATE habits SET name = '" + self.name + "', periodicity = '" + self.periodicity + "' WHERE id = '" + self.id + "'")
        return True
    
    def delete (self) -> bool:
        exec_query("DELETE FROM habits WHERE id = '" + self.id + "'")
        return True

    def setName (self, name) -> None:
        self.name = name
        return

    def setperiodicity (self, periodicity) -> None:
        self.periodicity = periodicity
        return

    def setId (self, id) -> None:
        self.id = id
        return



def getHabitByName (query: str) -> Habit:
    """ another whatever function """ 

    id, name, periodicity, created_at = exec_query("SELECT * FROM habits WHERE name = '" + query + "'").fetchone()
    return Habit(id, name, periodicity, created_at)



def listHabits () -> list[Habit]:
    """ this function is for whatever """

    q_results = exec_query("SELECT * FROM habits")
    habits = []
    for i in q_results.fetchall():
        habit = Habit(id=i[0], name=i[1], periodicity=i[2])
        habits.append(habit)

    return habits


def listHabitsByPeriodicity (periodicity: str) -> list[Habit]:
    """ """
    
    q_results = exec_query("SELECT * FROM habits WHERE periodicity = '" + periodicity + "'")
    return [Habit(id=i[0], name=i[1], periodicity=i[2]) for i in q_results.fetchall()]
