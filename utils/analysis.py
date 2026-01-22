from classes.activity import Activity
from utils.db import exec_query
from classes.habit import Habit
import time
import datetime



def getLongestStreakOfAllHabits (habits: list[Habit]) -> dict:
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


def getTimeOfFirstActivity (activities: list[Activity]) -> int:
    first_activity = float(activities[0])
    for act in activities:
        if float(act.time_executed) < first_activity:
            first_activity = float(act.time_executed)


def getLongestStreakForHabit (habit: Habit, cycles: int) -> int:
    activity_list = getActivityForXCycles(habit, cycles)
    streak = getLongestStreak(activity_list["last_cycles"])
    if activity_list["active_cycle"]:
        streak += 1

    return streak


def getActivityForXCycles (habit: Habit, cycles: int) -> dict:
    activities_res = exec_query("SELECT * FROM activity WHERE habit_id = '" + habit.id + "'").fetchall()
    activities = [Activity(act[0], act[1], act[2], act[3]) for act in activities_res]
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
        time_executed = i[2]
        if time_executed > current_cycle_starttime: 
            checked_off_current_cycle = True


    # activity last x cycles
    time_state = current_cycle_starttime

    cycles_checked_off = []
    for i in range(0, cycles):

        if time_state < time_of_first_activity:
            break

        for act in activities:

            time_executed = act[2]
            if act[2] < time_state and act[2] > (time_state - cycle_step_size):
                cycles_checked_off.append(True)
                continue

            cycles_checked_off.append(False)

        time_state -= cycle_step_size

    return {
        'active_cycle': checked_off_current_cycle,
        'last_cycles': cycles_checked_off
    }


def getLongestStreak (cycles_checked_off: list[bool]) -> int:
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