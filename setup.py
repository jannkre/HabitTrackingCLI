import sqlite3
from datetime import datetime, timedelta
from uuid import uuid4
import random

con = sqlite3.connect("data.db")

con.execute("CREATE TABLE habits (id, name, periodicity, created_at)")
con.execute("CREATE TABLE activity (id, habit_id, time_executed, notes)")

# SAMPLE VALUES - Habits
base_timestamp = datetime.now().timestamp()
con.execute("""INSERT INTO habits VALUES 
    ('id1', 'working out', 'Every day', '1769089130.034772'),
    ('id2', 'doing the dishes', 'Every day', '1769089130.034772'),
    ('id3', 'washing myself', 'Every week', '1769089130.034772'),
    ('id4', 'rubbing my belly', 'Every month', '1769089130.034772')
""")

# SAMPLE VALUES - Activity data for past 4 weeks
now = datetime.now()
activities = []

# Helper function to generate activity notes
def get_random_note(habit_name):
    notes_options = {
        'working out': ['Great session!', 'Felt energized', 'Tough but worth it', 'New personal best', ''],
        'doing the dishes': ['All clean!', 'Quick wash', 'Lots of dishes today', '', ''],
        'washing myself': ['Refreshing', 'Relaxing shower', '', ''],
        'rubbing my belly': ['Very satisfied', 'Feels good', '', '']
    }
    return random.choice(notes_options.get(habit_name, ['', '', '']))

for day in range(28):
    if random.random() < 0.80:
        activity_date = now - timedelta(days=day)
        hour = random.randint(6, 22)
        minute = random.randint(0, 59)
        activity_date = activity_date.replace(hour=hour, minute=minute, second=0, microsecond=0)
        timestamp = str(activity_date.timestamp())
        note = get_random_note('working out')
        activities.append((str(uuid4()), 'id1', timestamp, note))

for day in range(28):
    if random.random() < 0.90:
        activity_date = now - timedelta(days=day)
        hour = random.randint(8, 23)
        minute = random.randint(0, 59)
        activity_date = activity_date.replace(hour=hour, minute=minute, second=0, microsecond=0)
        timestamp = str(activity_date.timestamp())
        note = get_random_note('doing the dishes')
        activities.append((str(uuid4()), 'id2', timestamp, note))

for week in range(4):
    activity_date = now - timedelta(weeks=week)
    days_since_sunday = activity_date.weekday() + 1
    activity_date = activity_date - timedelta(days=days_since_sunday)
    hour = random.randint(18, 21)
    minute = random.randint(0, 59)
    activity_date = activity_date.replace(hour=hour, minute=minute, second=0, microsecond=0)
    timestamp = str(activity_date.timestamp())
    note = get_random_note('washing myself')
    activities.append((str(uuid4()), 'id3', timestamp, note))


activity_date = now - timedelta(days=15)
hour = random.randint(12, 20)
minute = random.randint(0, 59)
activity_date = activity_date.replace(hour=hour, minute=minute, second=0, microsecond=0)
timestamp = str(activity_date.timestamp())
note = get_random_note('rubbing my belly')
activities.append((str(uuid4()), 'id4', timestamp, note))

for activity in activities:
    con.execute("INSERT INTO activity VALUES (?, ?, ?, ?)", activity)

print(f"✓ Created {len(activities)} sample activities for the past 4 weeks")
print(f"  - Daily habits: ~22-25 activities each (80-90% completion)")
print(f"  - Weekly habit: 4 activities")
print(f"  - Monthly habit: 1 activity")

con.commit()