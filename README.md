# Habit Tracker CLI

This is an application for tracking habits locally through your CLI. The habit tracker covers all relevant functionalities to efficiently manage your routines, like
* Creating new habits (daily, weekly)
* Checking for the status of your habits (due / not due)
* Analyze for current streak
* Analyze for historical performance
* Manage habits (rename, delete, list)

All information is stored on a local _sqlite3_ database. For the CLI functionality the third-party-package _questionairy_ is used. 


## Installation
***

Install all necessary packages and create the local database with:
```
pip install -r requirements.txt
python setup.py
```

You can either start your instance without any sample data or you execute the command below to preload the database with sample data (4 weeks of activity data and 5 different habits)
```
python tests/preload_data.py
```

## Usage
***

```
python main.py
```

Using the main.py file, opens a CLI questionaire workflow to manage all given functionality.

## Examples


## Tests 
***
```
PYTHONPATH=. pytest
```


## Questions for feedback

- Is questionairy fine? Or do I need to expose the actual program through single separate files/CLIs? If yes, is a combination fine?
- In example