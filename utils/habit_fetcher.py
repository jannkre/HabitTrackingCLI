from utils.db import exec_query
from classes.habit import Habit


def getHabitByName (query: str) -> Habit:
    """ Retrieve all habits in the database by a given name """ 

    id, name, periodicity, created_at = exec_query("SELECT * FROM habits WHERE name = '" + query + "'").fetchone()
    return Habit(id, name, periodicity, created_at)



def listHabits () -> list[Habit]:
    """ Retrieve all habits in the database by a given name """

    q_results = exec_query("SELECT * FROM habits")
    habits = []
    for i in q_results.fetchall():
        habit = Habit(id=i[0], name=i[1], periodicity=i[2])
        habits.append(habit)

    return habits


def listHabitsByPeriodicity (periodicity: str) -> list[Habit]:
    """ Retrieve all habits by a periodicity """
    
    q_results = exec_query("SELECT * FROM habits WHERE periodicity = '" + periodicity + "'")
    return [Habit(id=i[0], name=i[1], periodicity=i[2]) for i in q_results.fetchall()]
