from utils.db import exec_write_query


class Activity:

    id: str
    habit_id: str
    time_executed: str|bool|None
    notes: str

    def __init__(self, id: str, habit_id: str, time_executed: str|bool=False, notes: str=""):
        self.id = id
        self.habit_id = habit_id
        self.time_executed = time_executed
        self.notes = notes
        return

    def setTimeExecuted (self, time_executed: str|bool):
        self.time_executed = time_executed

    def setNotes (self, notes: str):
        self.notes = notes

    def create (self) -> None:
        exec_write_query("INSERT INTO activity (id, habit_id, time_executed, notes) VALUES ('" + self.id + "', '" + self.habit_id + "', '" + self.time_executed + "', '" + self.notes + "')")
        return

    # def update (self) -> None:
    #     return

    # def delete (self) -> None:
    #     return