class Configuration:
    def __init__(self, menuAppearance: str="", toolbarAppearance: str="", categoryBarAppearance: str="", language: str="", currency: str="", programCloseBehavior: str="", backupOnTerminate: bool=False):
        self.menuAppearance = menuAppearance
        self.toolbarAppearance = toolbarAppearance
        self.categoryBarAppearance = categoryBarAppearance
        self.language = language
        self.currency = currency
        self.programCloseBehavior = programCloseBehavior
        self.backupOnTerminate = backupOnTerminate
    def save(self) -> bool:
        print(f"Saving configuration changes for ID: {self.id}...")
        print(f"  Menu Appearance: {self.menuAppearance}")
        print(f"  Language: {self.language}")
        print(f"  Backup on Terminate: {self.backupOnTerminate}")
        print("Configuration saved successfully.")
        return True

class Category:
    def __init__(self, name: str="", color: str="", 1=None):
        self.name = name
        self.color = color
        self.1 = 1
    def edit(self, newName: str, newColor: str) -> bool:
        def edit(self, newName: str, newColor: str) -> bool:
            if not self.id:
                print("Error: Cannot edit a category that is not saved or has no ID.")
                return False
            if not newName:
                print("Validation Error: Category name cannot be empty.")
                return False
            self.name = newName
            self.color = newColor
            success = MockDatabase.save_category(self)
            if success:
                print(f"Category '{self.name}' edited and saved.")
            return success
    def delete(self) -> bool:
                if getattr(category_obj, 'id', None) in cls._storage['categories']:
                    print(f"Category '{category_obj.name}' (ID: {category_obj.id}) deleted.")
                    tasks_in_category = [t for t in cls._storage['tasks'].values() if getattr(t, 'category_id', None) == category_obj.id]
                    for task in tasks_in_category:
                        if getattr(task, 'id', None) in cls._storage['tasks']:
                            del cls._storage['tasks'][task.id]
                            print(f"  - Associated task '{task.name}' deleted.")
                    del cls._storage['categories'][category_obj.id]
                    return True
                return False
        class UI: # Mock UI for confirmation dialog
            @classmethod
            def show_confirmation_dialog(cls, message: str) -> bool:
                print(f"UI: Displaying confirmation: {message}")
                return True # Simulate user confirmation for this example
        def delete(self) -> bool:
            if not self.id:
                print("Error: Cannot delete a category that is not saved or has no ID.")
                return False
            if not UI.show_confirmation_dialog(f"Are you sure you want to delete category '{self.name}' and all its tasks?"):
                print("Category deletion cancelled by user.")
                return False
            success = MockDatabase.delete_category(self)
            if success:
                print(f"Category '{self.name}' and all its tasks deleted successfully.")
            else:
                print(f"Error deleting category '{self.name}'.")
            return success
    def addTask(self, task: Task) -> bool:
                self.id = task_id; self.category_id = category_id
            def __repr__(self): return f"Task(id='{self.id}', category_id='{self.category_id}')"
        class MockDatabase:
            _storage = {'tasks': {}
        , 'categories': {}
        }
            @classmethod
            def get_category(cls, category_id): return cls._storage['categories'].get(category_id)
            @classmethod
            def save_task(cls, task_obj): print(f"Task '{task_obj.name}' saved."); return True
        def addTask(self, task: Task) -> bool:
            if not self.id:
                print("Error: Cannot add task to a category that is not saved or has no ID.")
                return False
            if not task or not hasattr(task, 'id'):
                print("Error: Invalid task object provided.")
                return False
            if task.category_id == self.id:
                print(f"Task '{task.id}' is already in category '{self.name}'.")
                return False
            task.category_id = self.id
            task.parent_task_id = None # A task can only be in a category OR under a parent task
            success = MockDatabase.save_task(task)
            if success:
                print(f"Task '{task.id}' successfully added to category '{self.name}'.")
            else:
                print(f"Failed to add task '{task.id}' to category '{self.name}'.")
            return success

class Database:
    def __init__(self):
        pass
    def saveTask(self, task: Task) -> bool:
        class MockDatabase:
            _storage = {'tasks': {}
        }
            _id_counter = 1
            @classmethod
            def _generate_id(cls, prefix="ID"): new_id = f"{prefix}-{cls._id_counter}"; cls._id_counter += 1; return new_id
            @classmethod
            def save_task(cls, task_obj):
                if not hasattr(task_obj, 'id') or task_obj.id is None: task_obj.id = cls._generate_id("TASK")
                cls._storage['tasks'][task_obj.id] = task_obj; print(f"Mock: Task '{task_obj.name}' (ID: {task_obj.id}) saved."); return True
        def saveTask(self, task: Task) -> bool:
            if not task:
                print("Error: Cannot save a None task object.")
                return False
            success = MockDatabase.save_task(task)
            if success:
                print(f"Database: Task '{task.name}' (ID: {task.id}) persisted successfully.")
            else:
                print(f"Database: Failed to persist task '{task.name}'.")
            return success
    def deleteTask(self, task: Task) -> bool:
        class MockDatabase:
            _storage = {'tasks': {}
        }
            @classmethod
            def delete_task(cls, task_obj):
                if getattr(task_obj, 'id', None) in cls._storage['tasks']:
                    print(f"Mock: Task '{task_obj.name}' (ID: {task_obj.id}) deleted.")
                    del cls._storage['tasks'][task_obj.id]
                    return True
                return False
        def deleteTask(self, task: Task) -> bool:
            if not task or not hasattr(task, 'id'):
                print("Error: Cannot delete invalid task object or task without ID.")
                return False
            success = MockDatabase.delete_task(task)
            if success:
                print(f"Database: Task '{task.name}' (ID: {task.id}) deleted successfully.")
            else:
                print(f"Database: Task '{task.name}' (ID: {task.id}) not found for deletion.")
            return success
    def saveCategory(self, category: Category) -> bool:
        class MockDatabase:
            _storage = {'categories': {}
        }
            _id_counter = 1
            @classmethod
            def _generate_id(cls, prefix="ID"): new_id = f"{prefix}-{cls._id_counter}"; cls._id_counter += 1; return new_id
            @classmethod
            def save_category(cls, category_obj):
                if not hasattr(category_obj, 'id') or category_obj.id is None: category_obj.id = cls._generate_id("CAT")
                cls._storage['categories'][category_obj.id] = category_obj; print(f"Mock: Category '{category_obj.name}' (ID: {category_obj.id}) saved."); return True
        def saveCategory(self, category: Category) -> bool:
            if not category:
                print("Error: Cannot save a None category object.")
                return False
            success = MockDatabase.save_category(category)
            if success:
                print(f"Database: Category '{category.name}' (ID: {category.id}) persisted successfully.")
            else:
                print(f"Database: Failed to persist category '{category.name}'.")
            return success
    def deleteCategory(self, category: Category) -> bool:
        class MockDatabase:
            _storage = {'categories': {}
        }
            @classmethod
            def delete_category(cls, category_obj):
                if getattr(category_obj, 'id', None) in cls._storage['categories']:
                    print(f"Mock: Category '{category_obj.name}' (ID: {category_obj.id}) deleted.")
                    del cls._storage['categories'][category_obj.id]
                    return True
                return False
        def deleteCategory(self, category: Category) -> bool:
            if not category or not hasattr(category, 'id'):
                print("Error: Cannot delete invalid category object or category without ID.")
                return False
            success = MockDatabase.delete_category(category)
            if success:
                print(f"Database: Category '{category.name}' (ID: {category.id}) deleted successfully.")
            else:
                print(f"Database: Category '{category.name}' (ID: {category.id}) not found for deletion.")
            return success
    def backup(self, location: str, name: str) -> bool:
        if not location or not name:
            print("Validation Error: Backup location and name are mandatory.")
            return False
        file_path = f"{location}/{name}.sqlite" # Assuming SQLite format
        print(f"Database: Initiating backup to: '{file_path}'")
        print(f"Database: Backup to '{file_path}' completed successfully.")
        return True

class Note:
    def __init__(self, content: str=""):
        self.content = content
    def edit(self, newContent: str) -> bool:
        def edit(self, newContent: str) -> bool:
            if not self.id:
                print("Error: Cannot edit a note that is not saved or has no ID.")
                return False
            if not newContent.strip():
                print("Validation Error: New note content cannot be empty.")
                return False
            self.content = newContent
            success = MockDatabase.save_note(self)
            if success:
                print(f"Note (ID: {self.id}) edited and saved.")
            return success
    def delete(self) -> bool:
                if getattr(note_obj, 'id', None) in cls._storage['notes']:
                    del cls._storage['notes'][note_obj.id]
                    print(f"Note (ID: {note_obj.id}) deleted.")
                    return True
                return False
        class UI: # Mock UI for checking selection
            @classmethod
            def is_note_selected(cls, note_id: str) -> bool:
                print(f"UI: Checking if note {note_id} is selected.")
                return True # Simulate a selected note
        def delete(self) -> bool:
            if not self.id:
                print("Error: Cannot delete a note that is not saved or has no ID.")
                return False
            if not UI.is_note_selected(self.id):
                print("Error: Note must be selected to be deleted.")
                return False
            success = MockDatabase.delete_note(self)
            if success:
                print(f"Note (ID: {self.id}) deleted successfully.")
            else:
                print(f"Error deleting note (ID: {self.id}).")
            return success

class PaymentDetails:
    def __init__(self, paymentPerHour: float=0.0, paymentForCompletion: float=0.0, isPaid: bool=False, terms: str="", paymentNote: str=""):
        self.paymentPerHour = paymentPerHour
        self.paymentForCompletion = paymentForCompletion
        self.isPaid = isPaid
        self.terms = terms
        self.paymentNote = paymentNote
    def edit(self, newPaymentPerHour: float, newPaymentForCompletion: float, newIsPaid: bool, newTerms: str, newPaymentNote: str) -> bool:
        def edit(self, newPaymentPerHour: float, newPaymentForCompletion: float, 
                 newIsPaid: bool, newTerms: str, newPaymentNote: str) -> bool:
            if not self.id:
                print("Error: Cannot edit payment details that are not saved or have no ID.")
                return False
            self.paymentPerHour = newPaymentPerHour
            self.paymentForCompletion = newPaymentForCompletion
            self.isPaid = newIsPaid
            self.terms = newTerms
            self.paymentNote = newPaymentNote
            success = MockDatabase.save_payment_details(self)
            if success:
                print(f"PaymentDetails (ID: {self.id}) edited and saved.")
            return success

class Task:
    def __init__(self, name: str="", color: str="", description: str="", priority: str="", dueDate: datetime.date=datetime.date.today(), isCompleted: bool=False, timer: Timer=None, paymentDetails: PaymentDetails=None, notes: List[Note]=None, *=None, 1=None, 1=None, 1=None):
        self.name = name
        self.color = color
        self.description = description
        self.priority = priority
        self.dueDate = dueDate
        self.isCompleted = isCompleted
        self.timer = timer
        self.paymentDetails = paymentDetails
        self.notes = notes
        self.* = *
        self.1 = 1
        self.1 = 1
        self.1 = 1
    def edit(self, newName: str, newDescription: str, newPriority: str, newDueDate: datetime.date, newColor: str, newCategoryId: str, newParentTaskId: str) -> bool:
                if from_date: self.date = from_date
                elif year and month and day: self.date = datetime.date(year, month, day)
                else: self.date = datetime.date.today()
            def __str__(self): return str(self.date)
            def __repr__(self): return self.__str__()
        class MockDatabase:
            _storage = {'tasks': {}
        , 'categories': {}
        }
            @classmethod
            def save_task(cls, task_obj): print(f"Task '{task_obj.name}' saved."); return True
            @classmethod
            def get_category(cls, category_id): return cls._storage['categories'].get(category_id) # Simplified
            @classmethod
            def get_task(cls, task_id): return cls._storage['tasks'].get(task_id)
        def edit(self, newName: str, newDescription: str, newPriority: str, newDueDate: Date, 
                 newColor: str, newCategoryId: str, newParentTaskId: str) -> bool:
            if not self.id:
                print("Error: Cannot edit a task that is not saved or has no ID.")
                return False
            if not newName:
                print("Validation Error: Task name cannot be empty.")
                return False
            self.name = newName
            self.description = newDescription
            self.priority = newPriority
            self.dueDate = newDueDate
            self.color = newColor
            if (newCategoryId and self.category_id != newCategoryId):
                if not MockDatabase.get_category(newCategoryId):
                    print(f"Error: Target category {newCategoryId} not found.")
                    return False
                self.category_id = newCategoryId
                self.parent_task_id = None # A task can only be in a category OR under a parent task
                print(f"Task '{self.name}' moved to new category '{newCategoryId}'.")
            if (newParentTaskId and self.parent_task_id != newParentTaskId):
                if not MockDatabase.get_task(newParentTaskId):
                    print(f"Error: Target parent task {newParentTaskId} not found.")
                    return False
                self.parent_task_id = newParentTaskId
                self.category_id = None # A task can only be in a category OR under a parent task
                print(f"Task '{self.name}' moved under new parent task '{newParentTaskId}'.")
            return MockDatabase.save_task(self)
    def move(self, targetEntityType: str, targetEntityId: str) -> bool:
            @classmethod
            def get_category(cls, category_id): return cls._storage['categories'].get(category_id)
            @classmethod
            def get_task(cls, task_id): return cls._storage['tasks'].get(task_id)
        def move(self, targetEntityType: str, targetEntityId: str) -> bool:
            if not self.id:
                print("Error: Cannot move a task that is not saved or has no ID.")
                return False
            if not targetEntityId:
                print("Error: Target entity ID cannot be empty.")
                return False
            if (targetEntityType == "Category" and self.category_id == targetEntityId) or \
               (targetEntityType == "Task" and self.parent_task_id == targetEntityId):
                print("Error: Task is already in the target location.")
                return False
            if targetEntityType == "Category":
                if not MockDatabase.get_category(targetEntityId):
                    print(f"Error: Target category '{targetEntityId}' not found.")
                    return False
                self.category_id = targetEntityId
                self.parent_task_id = None # A task can only be in a category OR under a parent task
                print(f"Task '{self.name}' moved to category '{targetEntityId}'.")
            elif targetEntityType == "Task":
                if not MockDatabase.get_task(targetEntityId):
                    print(f"Error: Target parent task '{targetEntityId}' not found.")
                    return False
                self.parent_task_id = targetEntityId
                self.category_id = None # A task can only be in a category OR under a parent task
                print(f"Task '{self.name}' moved under parent task '{targetEntityId}'.")
            else:
                print(f"Error: Invalid target entity type: {targetEntityType}")
                return False
            return MockDatabase.save_task(self)
    def delete(self) -> bool:
                if getattr(task_obj, 'id', None) in cls._storage['tasks']:
                    print(f"Task '{task_obj.name}' (ID: {task_obj.id}) deleted.")
                    subtasks_to_delete = [t for t in cls._storage['tasks'].values() if getattr(t, 'parent_task_id', None) == task_obj.id]
                    for subtask in subtasks_to_delete:
                        cls.delete_task(subtask)
                    del cls._storage['tasks'][task_obj.id]
                    return True
                return False
        class UI: # Mock UI for confirmation dialog
            @classmethod
            def show_confirmation_dialog(cls, message: str) -> bool:
                print(f"UI: Displaying confirmation: {message}")
                return True # Simulate user confirmation for this example
        def delete(self) -> bool:
            if not self.id:
                print("Error: Cannot delete a task that is not saved or has no ID.")
                return False
            if not UI.show_confirmation_dialog(f"Are you sure you want to delete task '{self.name}' and its subtasks?"):
                print("Task deletion cancelled by user.")
                return False
            success = MockDatabase.delete_task(self)
            if success:
                print(f"Task '{self.name}' and all its subtasks deleted successfully.")
            else:
                print(f"Error deleting task '{self.name}'.")
            return success
    def markCompleted(self) -> bool:
        def markCompleted(self) -> bool:
            if not self.id:
                print("Error: Cannot mark completed a task that is not saved or has no ID.")
                return False
            if self.isCompleted:
                print(f"Task '{self.name}' is already completed.")
                return False
            else:
                print(f"Error saving completed status for task '{self.name}'.")
            return success
    def markUncompleted(self) -> bool:
        def markUncompleted(self) -> bool:
            if not self.id:
                print("Error: Cannot mark uncompleted a task that is not saved or has no ID.")
                return False
            if not self.isCompleted:
                print(f"Task '{self.name}' is already uncompleted.")
                return False
            else:
                print(f"Error saving uncompleted status for task '{self.name}'.")
            return success
    def startTimer(self) -> bool:
            def start(self) -> bool: self.is_running = True; print("Timer started."); return True
        class MockDatabase:
            @classmethod
            def save_timer(cls, timer_obj): print("Timer saved."); return True
        def startTimer(self) -> bool:
            if not self.id:
                print("Error: Cannot start timer for a task that is not saved or has no ID.")
                return False
            if not self.timer:
                print("Error: Task has no associated timer object.")
                return False
                MockDatabase.save_timer(self.timer)
                print(f"Timer for task '{self.name}' started.")
            return success
    def pauseTimer(self) -> bool:
            def pause(self) -> bool: self.is_running = False; print("Timer paused."); return True
        class MockDatabase:
            @classmethod
            def save_timer(cls, timer_obj): print("Timer saved."); return True
        def pauseTimer(self) -> bool:
            if not self.id:
                print("Error: Cannot pause timer for a task that is not saved or has no ID.")
                return False
            if not self.timer:
                print("Error: Task has no associated timer object.")
                return False
            return success
    def resetTimer(self) -> bool:
            def reset(self) -> bool: print("Timer reset."); return True
        class MockDatabase:
            @classmethod
            def save_timer(cls, timer_obj): print("Timer saved."); return True
        def resetTimer(self) -> bool:
            if not self.id:
                print("Error: Cannot reset timer for a task that is not saved or has no ID.")
                return False
            if not self.timer:
                print("Error: Task has no associated timer object.")
                return False
            success = self.timer.reset()
            if success:
                MockDatabase.save_timer(self.timer)
                print(f"Timer for task '{self.name}' reset to 00:00:00.")
            return success
    def sumSubtasksTimers(self) -> datetime.time:
                self.timedelta = from_timedelta if from_timedelta else datetime.timedelta(hours=hour, minutes=minute, seconds=second)
                self.is_running = False
            def get_total_seconds(self) -> int: return int(self.timedelta.total_seconds())
            def add_time(self, other_time):
                if isinstance(other_time, Time): self.timedelta += other_time.timedelta
                elif isinstance(other_time, datetime.timedelta): self.timedelta += other_time
                return self
            def __str__(self):
                total_seconds = int(self.timedelta.total_seconds()); h, r = divmod(total_seconds, 3600); m, s = divmod(r, 60); return f"{h:02}:{m:02}:{s:02}"
            def __repr__(self): return self.__str__()
        class Timer:
            def __init__(self): self.currentTime = Time()
            @property
            def total_elapsed_time(self) -> datetime.timedelta: return self.currentTime.timedelta # Simplified for mock
        class Task: # Dummy Task for getting subtasks
            def __init__(self, task_id, parent_task_id=None, timer=None):
                self.id = task_id; self.parent_task_id = parent_task_id; self.timer = timer if timer else Timer()
        class MockDatabase:
            _storage = {'tasks': {}
        }
            @classmethod
            def get_subtasks(cls, parent_task_id):
                if not cls._storage['tasks']:
                    t1 = Task("TASK-1", None, Timer()); t1.timer.currentTime.add_time(datetime.timedelta(hours=1))
                    t2 = Task("TASK-2", "PARENT-1", Timer()); t2.timer.currentTime.add_time(datetime.timedelta(minutes=30))
                    t3 = Task("TASK-3", "PARENT-1", Timer()); t3.timer.currentTime.add_time(datetime.timedelta(minutes=45))
                    cls._storage['tasks'] = {"TASK-1": t1, "TASK-2": t2, "TASK-3": t3}
                return [task for task in cls._storage['tasks'].values() if getattr(task, 'parent_task_id', None) == parent_task_id]
        def sumSubtasksTimers(self) -> Time:
            if not self.id:
                print("Error: Cannot sum subtask timers for a task that is not saved or has no ID.")
                return Time() # Return an empty Time object
            total_time_delta = datetime.timedelta(0)
            subtasks = MockDatabase.get_subtasks(self.id)
            if not subtasks:
                print(f"No subtasks found for task '{self.name}'. Returning 00:00:00.")
                self.timer.currentTime.reset() # Reset parent timer if no subtasks
                return self.timer.currentTime
            for subtask in subtasks:
                if subtask.timer:
                    total_time_delta += subtask.timer.total_elapsed_time
            self.timer.currentTime = Time(from_timedelta=total_time_delta) # Update parent task's timer
            print(f"Total time from subtasks for '{self.name}': {self.timer.currentTime}")
            return self.timer.currentTime
    def sumSubtasksPayments(self) -> float:
                self.paymentPerHour = paymentPerHour
                self.paymentForCompletion = paymentForCompletion
            @property
            def total_payment(self) -> float:
                return self.paymentPerHour + self.paymentForCompletion
        class Task: # Dummy Task for getting subtasks
            def __init__(self, task_id, parent_task_id=None, payment_details=None):
                self.id = task_id; self.parent_task_id = parent_task_id; self.paymentDetails = payment_details if payment_details else PaymentDetails()
        class MockDatabase:
            _storage = {'tasks': {}
        }
            @classmethod
            def get_subtasks(cls, parent_task_id):
                if not cls._storage['tasks']:
                    t1 = Task("TASK-1");
                    t2 = Task("TASK-2", "PARENT-1", PaymentDetails(paymentPerHour=10.0, paymentForCompletion=50.0));
                    t3 = Task("TASK-3", "PARENT-1", PaymentDetails(paymentPerHour=5.0, paymentForCompletion=25.0));
                    cls._storage['tasks'] = {"TASK-1": t1, "TASK-2": t2, "TASK-3": t3}
                return [task for task in cls._storage['tasks'].values() if getattr(task, 'parent_task_id', None) == parent_task_id]
        def sumSubtasksPayments(self) -> float:
            if not self.id:
                print("Error: Cannot sum subtask payments for a task that is not saved or has no ID.")
                return 0.0
            total_payment = 0.0
            subtasks = MockDatabase.get_subtasks(self.id)
            if not subtasks:
                print(f"No subtasks found for task '{self.name}'. Returning 0.0.")
                return 0.0
            for subtask in subtasks:
                if subtask.paymentDetails:
                    total_payment += subtask.paymentDetails.total_payment
            if self.paymentDetails:
                self.paymentDetails.paymentForCompletion = total_payment # Or another appropriate field
                print(f"Total payment from subtasks for '{self.name}': {total_payment}")
            return total_payment

class Timer:
    def __init__(self, currentTime: datetime.time=datetime.time(0, 0, 0)):
        self.currentTime = currentTime
    def start(self) -> bool:
                self.timedelta = from_timedelta if from_timedelta else datetime.timedelta(hours=hour, minutes=minute, seconds=second)
                self.is_running = False
            def start(self): self.is_running = True; return True
            def add_time(self, other_time):
                if isinstance(other_time, datetime.timedelta): self.timedelta += other_time
                return self
            def __str__(self):
                total_seconds = int(self.timedelta.total_seconds()); h, r = divmod(total_seconds, 3600); m, s = divmod(r, 60); return f"{h:02}:{m:02}:{s:02}"
            def __repr__(self): return self.__str__()
        class MockDatabase:
            @classmethod
            def save_timer(cls, timer_obj): print(f"Timer (ID: {timer_obj.id}) saved."); return True
        def start(self) -> bool:
            if self.currentTime.is_running:
                print("Timer is already running.")
                return False
            self.currentTime.start()
            self._start_time = datetime.datetime.now()
            success = MockDatabase.save_timer(self)
            if success:
                print(f"Timer (ID: {self.id}) started. Current time: {self.currentTime}.")
            return success
    def pause(self) -> bool:
                self.timedelta = from_timedelta if from_timedelta else datetime.timedelta(hours=hour, minutes=minute, seconds=second)
                self.is_running = False
            def pause(self): self.is_running = False; return True
            def add_time(self, other_time):
                if isinstance(other_time, datetime.timedelta): self.timedelta += other_time
                return self
            def __str__(self):
                total_seconds = int(self.timedelta.total_seconds()); h, r = divmod(total_seconds, 3600); m, s = divmod(r, 60); return f"{h:02}:{m:02}:{s:02}"
            def __repr__(self): return self.__str__()
        class MockDatabase:
            @classmethod
            def save_timer(cls, timer_obj): print(f"Timer (ID: {timer_obj.id}) saved."); return True
        def pause(self) -> bool:
            if not self.currentTime.is_running:
                print("Timer is already paused.")
                return False
            self.currentTime.pause()
            if self._start_time:
                elapsed = datetime.datetime.now() - self._start_time
                self.currentTime.add_time(elapsed)
                self._start_time = None
            success = MockDatabase.save_timer(self)
            if success:
                print(f"Timer (ID: {self.id}) paused. Current time: {self.currentTime}.")
            return success
    def reset(self) -> bool:
            def reset(self): self.is_running = False; print("Time reset."); return True
            def __str__(self): return "00:00:00"
            def __repr__(self): return self.__str__()
        class MockDatabase:
            @classmethod
            def save_timer(cls, timer_obj): print(f"Timer (ID: {timer_obj.id}) saved."); return True
        def reset(self) -> bool:
            self.currentTime.reset()
            self._start_time = None
            success = MockDatabase.save_timer(self)
            if success:
                print(f"Timer (ID: {self.id}) reset to 00:00:00.")
            return success

if __name__ == "__main__":
    try:
        timer = Timer()
    except TypeError:
        timer = Timer()
    if hasattr(timer, 'start') and callable(getattr(timer, 'start')):
        timer.start()

