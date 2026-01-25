from classes.activity import Activity
from utils.db import exec_query
from classes.habit import Habit
import time
import datetime


def isHabitDue (habit: Habit) -> bool:
    """ Returns a boolean giving the information if a given habit is done in the currently active cycle """

    habit_activity = getActivityForXCycles(habit, 1)
    return habit_activity["active_cycle"] == False


def getLongestStreakOfAllHabits (habits: list[Habit]) -> dict:
    """ Returns the habit with the longest streak and the habit itself. It considers the entire history of activity """

    habit_longest_streak = None
    longest_streak = 0

    for habit in habits: 
        streak = getLongestStreakForHabit(habit, 1000)
        if streak > longest_streak:
            habit_longest_streak = habit
            longest_streak = streak

    return {
        "habit": habit_longest_streak,
        "longest_streak": longest_streak
    }


def getStreaksLastMonth (habits: list[Habit]) -> list[dict]:
    """ 
        Returns a list with each habit and its streak of the previous month
        For weekly habits it only considers the last 4 weeks. For daily habits it considers the last 30 days
        Its currently not accounting the active cycle (e.g. current day or week)
    """

    streaks = []

    for habit in habits:
        if habit.periodicity == "Every day":
            streaks.append({
                "habit": habit,
                "streak": getLongestStreakForHabit(habit, 30)
            })
        elif habit.periodicity == "Every week":
            streaks.append({
                "habit": habit,
                "streak": getLongestStreakForHabit(habit, 4)
            })

    return streaks


def getCurrentStreakOfHabit (habit: Habit) -> int:
    """ Returns the current length of the streak """

    current_streak = 0
    activity_list = getActivityForXCycles(habit, 10000)
    for act in activity_list["last_cycles"]:
        if act:
            current_streak += 1
        else: 
            break
    
    if activity_list["active_cycle"]:
        current_streak += 1
    
    return current_streak


def getTimeOfFirstActivity (activities: list[Activity]) -> int:
    """ Helper functionality to get the last activity and therefor the point in time to stop the comparison """

    first_activity = float(activities[0].time_executed)
    for act in activities:
        if float(act.time_executed) < first_activity:
            first_activity = float(act.time_executed)
    return first_activity


def getLongestStreakForHabit (habit: Habit, cycles: int) -> int:
    """ Analyses for the longest streak in the activtiy history. Its not accounting the current cycle (e.g. current day or week) and only checks in histroical data """

    activity_list = getActivityForXCycles(habit, cycles)
    streak = getLongestStreak(activity_list["last_cycles"])
    return streak


def getActivityForXCycles (habit: Habit, cycles: int) -> dict:
    """ Calculates the timespan for each cycle (e.g. monday to sunday for weekly for the last X weeks (cycles)) and checks if an activity can be found in the array of activities being created in between this timespan """

    activities_res = exec_query("SELECT * FROM activity WHERE habit_id = '" + habit.id + "'").fetchall()
    activities = [Activity(act[0], act[1], act[2], act[3]) for act in activities_res]

    if activities.__len__() == 0:
        return {
            "active_cycle": False,
            "last_cycles": []
        }

    time_of_first_activity = getTimeOfFirstActivity(activities)

    today = datetime.datetime.now()
    cycle_step_size = 0
    current_cycle_starttime = 0


    if habit.periodicity == "Every week":
        cycle_step_size = 7 * 24 * 60 * 60
        seconds_today = (today.hour * 60 * 60) + (today.minute * 60) + (today.second)
        full_days_to_previous_week = today.isoweekday() - 1
        seconds_full_days = full_days_to_previous_week * 24 * 60 * 60
        current_cycle_starttime = time.time() - seconds_full_days - seconds_today - 1
        
        
    elif habit.periodicity == "Every day":
        cycle_step_size = 1 * 24 * 60 * 60
        seconds_today = (today.hour * 60 * 60) + (today.minute * 60) + (today.second)
        current_cycle_starttime = time.time() - seconds_today - 1


    # activity current cycle
    checked_off_current_cycle = False
    for i in activities:
        time_executed = float(i.time_executed)
        if time_executed > current_cycle_starttime: 
            checked_off_current_cycle = True


    # activity last x cycles
    time_state = current_cycle_starttime

    cycles_checked_off = []
    for i in range(0, cycles):

        if time_state < time_of_first_activity:
            break

        checked_off = False
        for act in activities:
            time_executed = float(act.time_executed)
            if float(act.time_executed) < time_state and float(act.time_executed) > (time_state - cycle_step_size):
                checked_off = True

        cycles_checked_off.append(checked_off)
        time_state -= cycle_step_size

    return {
        'active_cycle': checked_off_current_cycle,
        'last_cycles': cycles_checked_off
    }



def getLongestStreak (cycles_checked_off: list[bool]) -> int:
    """ Based on the array with checked/not-checked entries for each cycle, analyses the longest streak in the array """

    longest_streak = 0
    current_streak_count = 0

    for check in cycles_checked_off:
        if check == True:
            current_streak_count += 1
        else:
            if current_streak_count > longest_streak:
                longest_streak = current_streak_count
            current_streak_count = 0

    return longest_streak