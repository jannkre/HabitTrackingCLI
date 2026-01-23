from time import time
from uuid import uuid4
import questionary
from classes.activity import Activity
from classes.habit import Habit
from utils.habit_fetcher import getHabitByName, listHabits, listHabitsByPeriodicity
from utils.analysis import getCurrentStreakOfHabit, getLongestStreakForHabit, getLongestStreakOfAllHabits, getStreaksLastMonth, isHabitDue
from utils.constants import possible_periodicity_values
from utils.user_flows import constructHabitAnalysisForm, intent_recognition_form, constructCreateActivityForm, constructManageHabitsForm, create_habit_form



def manageQuestioning () -> None:
    print("\n*** This is your personal habit tracker! ***\n")

    print("This is the status of your habits:\n")

    for habit in listHabits():
        init_text = habit.name + " - Periodicity: " + habit.periodicity + " - Current streak: " + str(getCurrentStreakOfHabit(habit)) + " - Is due: "
        if isHabitDue(habit):
            print(init_text + "Yes")
        else: 
            print(init_text + "No")
        
    print("\n\nPress Control + C to navigate back or exit the tool.\n")


    while True:

        resp = intent_recognition_form.ask()
        if resp.get("intent") == None:
            break

        try:
            # MANAGE EXISTING HABITS FLOW #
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


            # CREATE A NEW HABIT FLOW #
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


            # LIST HABITS FLOW #
            elif resp["intent"] == "List my habits":
                print("\n")
                periodicity_selection = questionary.select("Which habits do you want to see?", ["All", "All daily habits", "All weekly habits"]).ask()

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
                
                print("\n")


            # TRACK ACTIVITY FLOW #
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
    

            # ANALYTICS FLOW #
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
        except: 
            print("Press Control + C again to exit your tracker.")

        print("\n")


if __name__ == "__main__":
    manageQuestioning()