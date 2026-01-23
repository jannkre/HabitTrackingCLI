import questionary
from utils.habit_fetcher import listHabits
from utils.constants import possible_periodicity_values


# ENTRY FORM
intent_recognition_form = questionary.form(
    intent = questionary.select("What do you want to do?", ["Check off a task", "List my habits", "Analyse my activity (incl. streak)", "Create a habit", "Manage my habits"])
)

# MANAGE HABITS INTENT
def constructManageHabitsForm () -> questionary.Form:
    """ Construct the form to manage habits with the uptodate list of habits in the database """

    manage_habits_form = questionary.form(
        intent = questionary.select("What do you want to do with your habits?", ["Delete a habit", "Rename a habit", "Change periodicity"]),
        habit = questionary.select("Which habit do you have in mind", [hb.name for hb in listHabits()])
    )
    return manage_habits_form

# FORM FOR CREATING A HABIT
create_habit_form = questionary.form(
    name = questionary.text("How should the habit be called?"),
    periodicity = questionary.select("How often do you want to do that habit?", possible_periodicity_values)
)

# FORM TO TRACK HABIT ACITIVITY
def constructCreateActivityForm () -> questionary.Form:
    """ Construct the form to create an activity with the uptodate list of habits in the database """

    create_activity_form = questionary.form(
        habit = questionary.select("Which habit did you just completed?", [hb.name for hb in listHabits()]),
        notes = questionary.text("Anything you want to save as a note?")
    )
    return create_activity_form

# FORM TO SELECT ANALYTICS TASK
def constructHabitAnalysisForm () -> questionary.Form:
    """ Construct the form to start an analysis with the uptodate list of habits in the database """

    get_analytics_form = questionary.form(
        analysis_type = questionary.select("What do you wanna know?", [
            "Current streak for each of my habits", 
            "Longest streak of all my habits",
            "Stats of one habit",
            "Last 30 days performance",
            "Habits due"
        ])
    )
    return get_analytics_form