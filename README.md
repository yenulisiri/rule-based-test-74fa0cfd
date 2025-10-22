# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall allow creating new tasks and subtasks.",
      "The system shall allow editing existing tasks and their attributes (notes, creation time, priority, due date, payment details).",
      "The system shall allow creating new categories of tasks.",
      "The system shall allow editing existing categories.",
      "The system shall allow deleting tasks and categories.",
      "The system shall allow moving tasks between categories or parent tasks.",
      "The system shall allow sorting tasks by their attributes (creation time, priority, due date).",
      "The system shall manage the view of tasks (expanded, collapsed).",
      "The system shall allow starting and pausing a task timer.",
      "The system shall allow marking a task as completed.",
      "The system shall allow marking a task as uncompleted.",
      "The system shall export all tasks in a CSV file.",
      "The system shall perform automatic backups.",
      "The system shall backup the database to a specified SQLite file.",
      "The system shall store payment details for tasks.",
      "The system shall store multiple notes for each task.",
      "The system shall compute time spent on each task using timers.",
      "The system shall display a pop-up window for creating a new task.",
      "The system shall validate if the task 'name' field is completed before saving.",
      "The system shall warn the user with a pop-up box if a mandatory field is incomplete.",
      "The system shall not allow adding a new task if no category is available.",
      "The system shall save new tasks and their attributes, nested in the selected category.",
      "The system shall display a pop-up window for creating a new subtask (without a category field).",
      "The system shall sum the timers of each subtask of a parent task and return the result to the parent task's timer.",
      "The system shall not allow creating a new subtask if no parent task is selected.",
      "The system shall save new subtasks and their attributes, nested in the parent task.",
      "The system shall display a pop-up window for editing tasks.",
      "The system shall save edited tasks and their attributes.",
      "The system shall move edited tasks to a new category or parent task if the location is changed.",
      "The system shall change the mouse pointer to indicate task movement.",
      "The system shall save the new location of a moved task.",
      "The system shall display a dialog box asking for deletion confirmation for tasks/subtasks.",
      "The system shall delete the selected task and any subtasks within it upon user confirmation.",
      "The system shall cancel the delete action if not confirmed by the user.",
      "The system shall check the checkbox of a selected task when marked completed.",
      "The system shall save a task's completed status.",
      "The system shall uncheck the checkbox of a selected task when marked uncompleted.",
      "The system shall save a task's uncompleted status.",
      "The system shall start running the selected task\u2019s timer.",
      "The system shall continue a task timer from its last saved state or start from 00:00:00.",
      "The system shall pause the selected task\u2019s timer.",
      "The system shall display a pop-up window for editing payment details.",
      "The system shall save new payment details for a task.",
      "The system shall sum the payments of each subtask and return the total to the current task's payment.",
      "The system shall display a pop-up window with a form to add new notes.",
      "The system shall save new notes.",
      "The system shall delete selected notes.",
      "The system shall display a pop-up window with available notes for a task.",
      "The system shall display a pop-up window for creating a new category.",
      "The system shall save new categories and their attributes.",
      "The system shall display a pop-up window for editing categories.",
      "The system shall not allow editing a category if no category is selected.",
      "The system shall save edited categories and their attributes.",
      "The system shall display a dialog box asking for deletion confirmation for categories.",
      "The system shall delete the selected category and any tasks within it upon user confirmation.",
      "The system shall unravel nested subtasks and display all tasks/subtasks in a flat list view.",
      "The system shall sort the entire list, including subtasks, when sorting in flat view.",
      "The system shall expand all tasks that have nested subtasks.",
      "The system shall hide nested subtasks of all expanded tasks.",
      "The system shall hide the main Todomoo window and create a system tray icon.",
      "The system shall display completed tasks in the task list.",
      "The system shall hide completed tasks from the task list.",
      "The system shall save unsaved changes and terminate the program upon exit.",
      "The system shall open a window for the user to choose the location and name when exporting to CSV.",
      "The system shall prevent saving CSV files if the name field is not completed.",
      "The system shall save all tasks in a default SQLite database for backup.",
      "The system shall open a window for the user to choose the location and name when backing up to SQLite.",
      "The system shall prevent saving SQLite backup files if the name field is not completed.",
      "The system shall display a window with configuration options.",
      "The system shall save all new configuration changes.",
      "The system shall display a window informing the user about the program version and available updates.",
      "The system shall connect to the Internet to check for available updates.",
      "The system shall open a browser with the URL of the Todomoo Website.",
      "The system shall open a browser with the URL of Todomoo\u2019s project page on SourceForge.net.",
      "The system shall display a pop-up window with information about Todomoo (license, creators, etc.)."
    ],
    "non_functional_requirements": [
      "The system shall be available in English, Italian, French, and Portuguese.",
      "The system shall be easy to use.",
      "The system shall be fully portable (using SQLite).",
      "The system shall be free software.",
      "The system shall be open source.",
      "The system shall be installable on any operating system (Unix-like and Windows).",
      "The system shall have minimal memory requirements.",
      "The system shall have minimal disk space requirements.",
      "The system shall have minimal processing power requirements.",
      "The system shall provide ease and functionality without any charge.",
      "The system's safety and security requirements shall be specified by the GNU GPL license.",
      "The system shall possess handy organization tools.",
      "The system shall have a practical interface."
    ],
    "constraints": [
      "The software is licensed under GPL (General Public License).",
      "Contributors must accept and agree to the terms and conditions of the GPL license.",
      "A new task cannot be added if the 'name' field is not completed.",
      "A new task cannot be added if there is not a category to add the new task.",
      "A new subtask cannot be added if the 'name' field is not completed.",
      "A new subtask cannot be added if there is not a task selected to nest it in.",
      "An edited task cannot be saved if its new name is empty.",
      "A task must be selected before the user chooses to edit it.",
      "There must be at least one different category or task to move to for the 'move task' function.",
      "A task must be selected before the user chooses to move it.",
      "There must be a selected task before the user chooses to delete it.",
      "There must be a selected and uncompleted task before the user chooses to mark it completed.",
      "There must be a selected and completed task before the user chooses to mark it uncompleted.",
      "There must be a selected task before the user chooses to start its timer.",
      "There must be a selected task before the user chooses to pause its timer.",
      "There must be a selected task before the user chooses to edit its payment details.",
      "There must be a selected task before the user chooses to create a new note.",
      "There must be a selected note to be able to delete it (from the new note dialog).",
      "There must be a selected task before the user chooses to view its notes.",
      "The selected task must have at least one note to view notes.",
      "There must be a selected note to be able to delete it (from the view notes dialog).",
      "A new category cannot be added if the 'name' field is not completed.",
      "An edited category cannot be saved if its new name is empty.",
      "There must be a category selected before the user chooses to edit it.",
      "There must be a selected category before the user chooses to delete it.",
      "Completed tasks must be hidden for the user to be able to choose 'show completed tasks'.",
      "Completed tasks must be shown for the user to be able to choose 'hide completed tasks'.",
      "The user must complete the name of the file when exporting tasks to CSV.",
      "The user must complete the name of the file when backing up the database to a specific location.",
      "There must be an Internet connection to check for updates.",
      "There must be an Internet connection to visit the Todomoo Website.",
      "There must be an Internet connection to visit the project page on SourceForge.net.",
      "Todomoo requires the existence of a graphics card and a graphical interface to operate."
    ],
    "uml_entities": [
      {
        "name": "Task",
        "attributes": [
          "name: String",
          "color: String",
          "description: String",
          "priority: String",
          "dueDate: Date",
          "isCompleted: Boolean",
          "timer: Timer",
          "paymentDetails: PaymentDetails",
          "notes: List<Note>"
        ],
        "methods": [
          "create()",
          "edit()",
          "move(target)",
          "delete()",
          "markCompleted()",
          "markUncompleted()",
          "startTimer()",
          "pauseTimer()",
          "resetTimer()",
          "sumSubtasksTimers()",
          "sumSubtasksPayments()"
        ]
      },
      {
        "name": "Category",
        "attributes": [
          "name: String",
          "color: String"
        ],
        "methods": [
          "create()",
          "edit()",
          "delete()",
          "addTask(task: Task)"
        ]
      },
      {
        "name": "Note",
        "attributes": [
          "content: String"
        ],
        "methods": [
          "add()",
          "edit()",
          "delete()"
        ]
      },
      {
        "name": "PaymentDetails",
        "attributes": [
          "paymentPerHour: Double",
          "paymentForCompletion: Double",
          "isPaid: Boolean",
          "terms: String",
          "paymentNote: String"
        ],
        "methods": [
          "edit()"
        ]
      },
      {
        "name": "Timer",
        "attributes": [
          "currentTime: Time"
        ],
        "methods": [
          "start()",
          "pause()",
          "reset()"
        ]
      },
      {
        "name": "Configuration",
        "attributes": [
          "menuAppearance: String",
          "toolbarAppearance: String",
          "categoryBarAppearance: String",
          "language: String",
          "currency: String",
          "programCloseBehavior: String",
          "backupOnTerminate: Boolean"
        ],
        "methods": [
          "save()"
        ]
      },
      {
        "name": "Database",
        "attributes": [],
        "methods": [
          "saveTask(task: Task)",
          "deleteTask(task: Task)",
          "saveCategory(category: Category)",
          "deleteCategory(category: Category)",
          "backup(location: String, name: String)"
        ]
      }
    ],
    "relationships": [
      {
        "from": "Category",
        "to": "Task",
        "type": "composition",
        "label": "contains"
      },
      {
        "from": "Task",
        "to": "Task",
        "type": "composition",
        "label": "contains subtask"
      },
      {
        "from": "Task",
        "to": "Note",
        "type": "composition",
        "label": "has"
      },
      {
        "from": "Task",
        "to": "PaymentDetails",
        "type": "composition",
        "label": "has"
      },
      {
        "from": "Task",
        "to": "Timer",
        "type": "composition",
        "label": "has"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "TodomooUI",
          "type": "boundary"
        },
        {
          "name": "TaskController",
          "type": "control"
        },
        {
          "name": "TaskEntity",
          "type": "entity"
        },
        {
          "name": "CategoryEntity",
          "type": "entity"
        },
        {
          "name": "Database",
          "type": "database"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "TodomooUI",
          "message": "Select 'Task: New task'"
        },
        {
          "order": 2,
          "from": "TodomooUI",
          "to": "TodomooUI",
          "message": "Display 'New Task' pop-up window"
        },
        {
          "order": 3,
          "from": "User",
          "to": "TodomooUI",
          "message": "Enter task details (name, category), press 'Add'"
        },
        {
          "order": 4,
          "from": "TodomooUI",
          "to": "TaskController",
          "message": "createTask(taskDetails)"
        },
        {
          "order": 5,
          "from": "TaskController",
          "to": "TaskEntity",
          "message": "validateTaskName(taskName)"
        },
        {
          "order": 6,
          "from": "TaskEntity",
          "to": "TaskController",
          "message": "return validationResult (e.g., name not empty)"
        },
        {
          "order": 7,
          "from": "TaskController",
          "to": "CategoryEntity",
          "message": "checkCategoryExists(categoryId)"
        },
        {
          "order": 8,
          "from": "CategoryEntity",
          "to": "TaskController",
          "message": "return categoryAvailability"
        },
        {
          "order": 9,
          "from": "TaskController",
          "to": "Database",
          "message": "saveTask(taskData)"
        },
        {
          "order": 10,
          "from": "Database",
          "to": "TaskController",
          "message": "return success"
        },
        {
          "order": 11,
          "from": "TaskController",
          "to": "TodomooUI",
          "message": "taskCreatedSuccessfully()"
        },
        {
          "order": 12,
          "from": "TodomooUI",
          "to": "TodomooUI",
          "message": "Close 'New Task' pop-up and display new task"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A_User"
        },
        {
          "name": "Internet Service",
          "alias": "A_Internet"
        }
      ],
      "system_boundary": {
        "name": "Todomoo System",
        "use_cases": [
          {
            "name": "Create Task",
            "alias": "UC_CreateTask"
          },
          {
            "name": "Create Subtask",
            "alias": "UC_CreateSubtask"
          },
          {
            "name": "Edit Task",
            "alias": "UC_EditTask"
          },
          {
            "name": "Move Task",
            "alias": "UC_MoveTask"
          },
          {
            "name": "Delete Task",
            "alias": "UC_DeleteTask"
          },
          {
            "name": "Mark Task Completed",
            "alias": "UC_MarkCompleted"
          },
          {
            "name": "Mark Task Uncompleted",
            "alias": "UC_MarkUncompleted"
          },
          {
            "name": "Start Task Timer",
            "alias": "UC_StartTimer"
          },
          {
            "name": "Pause Task Timer",
            "alias": "UC_PauseTimer"
          },
          {
            "name": "Edit Payment Details",
            "alias": "UC_EditPayment"
          },
          {
            "name": "Create Note",
            "alias": "UC_CreateNote"
          },
          {
            "name": "View Notes",
            "alias": "UC_ViewNotes"
          },
          {
            "name": "Create Category",
            "alias": "UC_CreateCategory"
          },
          {
            "name": "Edit Category",
            "alias": "UC_EditCategory"
          },
          {
            "name": "Delete Category",
            "alias": "UC_DeleteCategory"
          },
          {
            "name": "Apply Flat View",
            "alias": "UC_FlatView"
          },
          {
            "name": "Expand All Tasks",
            "alias": "UC_ExpandAll"
          },
          {
            "name": "Collapse All Tasks",
            "alias": "UC_CollapseAll"
          },
          {
            "name": "Minimize to Tray",
            "alias": "UC_Minimize"
          },
          {
            "name": "Show Completed Tasks",
            "alias": "UC_ShowCompleted"
          },
          {
            "name": "Hide Completed Tasks",
            "alias": "UC_HideCompleted"
          },
          {
            "name": "Exit Application",
            "alias": "UC_Exit"
          },
          {
            "name": "Export Tasks to CSV",
            "alias": "UC_ExportCSV"
          },
          {
            "name": "Backup Database (Default)",
            "alias": "UC_BackupDefault"
          },
          {
            "name": "Backup Database (Custom Location)",
            "alias": "UC_BackupCustom"
          },
          {
            "name": "Configure Application Options",
            "alias": "UC_ConfigureOptions"
          },
          {
            "name": "Check for Updates",
            "alias": "UC_CheckUpdates"
          },
          {
            "name": "Visit Todomoo Website",
            "alias": "UC_VisitWebsite"
          },
          {
            "name": "Visit SourceForge Project Page",
            "alias": "UC_VisitSourceForge"
          },
          {
            "name": "View About Information",
            "alias": "UC_About"
          }
        ]
      },
      "associations": [
        {
          "from": "A_User",
          "to": "UC_CreateTask"
        },
        {
          "from": "A_User",
          "to": "UC_CreateSubtask"
        },
        {
          "from": "A_User",
          "to": "UC_EditTask"
        },
        {
          "from": "A_User",
          "to": "UC_MoveTask"
        },
        {
          "from": "A_User",
          "to": "UC_DeleteTask"
        },
        {
          "from": "A_User",
          "to": "UC_MarkCompleted"
        },
        {
          "from": "A_User",
          "to": "UC_MarkUncompleted"
        },
        {
          "from": "A_User",
          "to": "UC_StartTimer"
        },
        {
          "from": "A_User",
          "to": "UC_PauseTimer"
        },
        {
          "from": "A_User",
          "to": "UC_EditPayment"
        },
        {
          "from": "A_User",
          "to": "UC_CreateNote"
        },
        {
          "from": "A_User",
          "to": "UC_ViewNotes"
        },
        {
          "from": "A_User",
          "to": "UC_CreateCategory"
        },
        {
          "from": "A_User",
          "to": "UC_EditCategory"
        },
        {
          "from": "A_User",
          "to": "UC_DeleteCategory"
        },
        {
          "from": "A_User",
          "to": "UC_FlatView"
        },
        {
          "from": "A_User",
          "to": "UC_ExpandAll"
        },
        {
          "from": "A_User",
          "to": "UC_CollapseAll"
        },
        {
          "from": "A_User",
          "to": "UC_Minimize"
        },
        {
          "from": "A_User",
          "to": "UC_ShowCompleted"
        },
        {
          "from": "A_User",
          "to": "UC_HideCompleted"
        },
        {
          "from": "A_User",
          "to": "UC_Exit"
        },
        {
          "from": "A_User",
          "to": "UC_ExportCSV"
        },
        {
          "from": "A_User",
          "to": "UC_BackupDefault"
        },
        {
          "from": "A_User",
          "to": "UC_BackupCustom"
        },
        {
          "from": "A_User",
          "to": "UC_ConfigureOptions"
        },
        {
          "from": "A_User",
          "to": "UC_CheckUpdates"
        },
        {
          "from": "A_User",
          "to": "UC_VisitWebsite"
        },
        {
          "from": "A_User",
          "to": "UC_VisitSourceForge"
        },
        {
          "from": "A_User",
          "to": "UC_About"
        },
        {
          "from": "A_Internet",
          "to": "UC_CheckUpdates"
        },
        {
          "from": "A_Internet",
          "to": "UC_VisitWebsite"
        },
        {
          "from": "A_Internet",
          "to": "UC_VisitSourceForge"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-74fa0cfd/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-74fa0cfd/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
