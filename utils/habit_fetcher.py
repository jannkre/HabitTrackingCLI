from utils.db import exec_query
from classes.habit import Habit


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
