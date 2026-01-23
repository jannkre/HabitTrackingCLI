from time import time
from uuid import uuid4
import questionary
from classes.activity import Activity
from classes.habit import Habit, getHabitByName, listHabits, listHabitsByPeriodicity
from utils.analysis import getCurrentStreakOfHabit, getLongestStreakForHabit, getLongestStreakOfAllHabits, getStreaksLastMonth, isHabitDue
from utils.constants import possible_periodicity_values
from utils.user_flows import constructHabitAnalysisForm, intent_recognition_form, constructCreateActivityForm, constructManageHabitsForm, create_habit_form



# o A user can define multiple habits in the application. A habit has a task specification and a periodicity.
# o A task can be completed, i.e., “checked-off”, by a user at any point in time.

# o Each task needs to be checked-off at least once during the period the user defined for the respective habit. If a user misses to complete a habit during the specified period, the user is said to break the habit.
# o If a user manages to complete the task of a habit x consecutive periods in a row, I.e., without breaking the habit, we say that the user established a streak of x periods. For instance, if a user wants to work out every day and does so for two full weeks, they establish a 14-day streak of working out.
# o The habits users enter in the app are not only stored but can also be analysed. Users want answers to several questions like: 
# What's the list of my current daily habits? 


# what’s my longest habit streak? -> utils.analysis.getLongestStreakOfAllHabits
# With which habits did I struggle most last month? -> utils.analysis.getStreaksLastMonth
# - return the longest run streak of all defined habits, -> utils.analysis.getLongestStreakOfAllHabits
# - and return the longest run streak for a given habit. -> utils.analysis.getLongestStreakForHabit



def manageQuestioning () -> None:
    print("\nThis is your personal habit tracker!\n\n")

    while True:

        resp = intent_recognition_form.ask()

        if resp["intent"] == "Manage my habits":
            resp = constructManageHabitsForm().ask()
            habit = getHabitByName(resp["habit"])

            match resp["intent"]:

                case "Delete a habit":
                    confirm_resp = questionary.confirm("Are you sure?").ask()
                    if confirm_resp == True:
                        habit.delete()
                    print("\n\nYour habit has been succesfully deleted.\n\n")

                case "Rename a habit":
                    name_resp = questionary.text("How should the habit be called?").ask()
                    habit.setName(name_resp)
                    habit.update()
                    print("\n\nYour habit has been succesfully renamed.\n\n")

                case "Change periodicity":
                    periodicity_resp = questionary.select("How often do you want to do that habit?", possible_periodicity_values).ask()
                    habit.setperiodicity(periodicity_resp)
                    habit.update()
                    print("\n\nThe periodicity of your habit has been successfully changed.\n\n")


        elif resp["intent"] == "Create a habit":
            resp = create_habit_form.ask()
            habit = Habit(
                name=resp["name"],
                periodicity=resp["periodicity"],
                # todo: switch this initialization to the .create functionality
                id=uuid4().__str__(),
                created_at=time().__str__()
            )
            habit.create()
            print("\n\nYour habit has been succesfully created.\n\n")

        elif resp["intent"] == "List my habits":
            print("\n")
            periodicity_selection = questionary.select("Which habits do you want to see?", ["All", "All daily habits", "All weekly habits", "All monthly habits"]).ask()

            match periodicity_selection:

                case "All":
                    for i in listHabits():
                        print(i.name + " (" + i.periodicity + ")")

                case "All daily habits":
                    for i in listHabitsByPeriodicity("Every day"):
                        print (i.name)

                case "All weekly habits":
                    for i in listHabitsByPeriodicity("Every week"):
                        print(i.name)

                case "All monthly habits":
                    for i in listHabitsByPeriodicity("Every month"):
                        print(i.name)
            
            print("\n")

        elif resp["intent"] == "Check off a task":
            resp = constructCreateActivityForm().ask()
            habit = getHabitByName(resp["habit"])
            activity = Activity(
                id=uuid4().__str__(),
                habit_id=habit.id,
                time_executed=time().__str__(),
                notes=resp["notes"]
            )
            activity.create()
            print("\n\nYour activity has been created! Go to analysis for seeing your streak and furhter stats.")
 
        elif resp["intent"] == "Analyse my activity (incl. streak)":
            resp = constructHabitAnalysisForm().ask()

            match resp["analysis_type"]:
                case "Stats of one habit":
                    habit_resp = questionary.select("For which habit do you want to have your stats?", [hb.name for hb in listHabits()]).ask()
                    habit = getHabitByName(habit_resp)

                    if isHabitDue(habit):
                        print("\nIs due: Yes")
                    else:
                        print("\nIs due: No")
                    print("Current streak: " + str(getCurrentStreakOfHabit(habit)))
                    print("Longest streak last 30 days: " + str(getStreaksLastMonth([habit])[0]["streak"]))
                    print("Longest streak all time: " + str(getLongestStreakForHabit(habit, 1000)))
                    
                case "Current streak for each of my habits":
                    print("\nHere are your current streaks:\n")
                    for habit in listHabits():
                        print(habit.name + ": " + str(getCurrentStreakOfHabit(habit)))
                
                case "Longest streak of all my habits":
                    print("\n Here is your longest streak of all habits: \n")
                    strk = getLongestStreakOfAllHabits(listHabits())
                    print(strk["habit"].name + " (" + strk["habit"].periodicity + "): " + str(strk["longest_streak"]))
                
                case "Last 30 days performance":
                    streaks = getStreaksLastMonth(listHabits())
                    print("\nHere is your longest streak for the last month for each of your habits: \n")
                    for strk in streaks:
                        print(strk["habit"].name + " (" + strk["habit"].periodicity + "): " + str(strk["streak"]))

                case "Habits due":
                    for habit in listHabits():
                        if isHabitDue(habit):
                            print(habit.name + ": Due")
                        else:
                            print(habit.name + ": Done!")

        print("\n")


if __name__ == "__main__":
    manageQuestioning()