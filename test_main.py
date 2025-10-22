import unittest
from unittest.mock import patch, MagicMock
from datetime import date, datetime, timedelta
from typing import List

from main import Configuration, Category, Database, Note, PaymentDetails, Task, Timer, Time


class TestConfiguration(unittest.TestCase):

    def test_configuration_creation(self):
        config = Configuration(menuAppearance="Dark", toolbarAppearance="Light", categoryBarAppearance="Default",
                               language="English", currency="USD", programCloseBehavior="Minimize", backupOnTerminate=True)
        self.assertEqual(config.menuAppearance, "Dark")
        self.assertEqual(config.backupOnTerminate, True)

    @patch('builtins.print')
    def test_configuration_save(self, mock_print):
        config = Configuration(menuAppearance="Dark", language="English", backupOnTerminate=True)
        config.id = "CONFIG-1"
        result = config.save()
        self.assertTrue(result)
        mock_print.assert_called()  # Check that print was called


class TestCategory(unittest.TestCase):

    def test_category_creation(self):
        category = Category(name="Work", color="Blue")
        self.assertEqual(category.name, "Work")
        self.assertEqual(category.color, "Blue")

    @patch('main.MockDatabase.save_category', return_value=True)
    @patch('builtins.print')
    def test_category_edit(self, mock_print, mock_save):
        category = Category(name="Old", color="Gray")
        category.id = "CAT-1"
        result = category.edit(newName="New", newColor="Red")
        self.assertTrue(result)
        self.assertEqual(category.name, "New")
        self.assertEqual(category.color, "Red")
        mock_save.assert_called_once_with(category)

    @patch('main.MockDatabase.save_category', return_value=True)
    def test_category_edit_no_id(self, mock_save):
        category = Category(name="Old", color="Gray")
        result = category.edit(newName="New", newColor="Red")
        self.assertFalse(result)
        mock_save.assert_not_called()

    @patch('main.MockDatabase.save_category', return_value=True)
    def test_category_edit_empty_name(self, mock_save):
        category = Category(name="Old", color="Gray")
        category.id = "CAT-1"
        result = category.edit(newName="", newColor="Red")
        self.assertFalse(result)
        self.assertEqual(category.name, "Old")
        mock_save.assert_not_called()

    @patch('main.MockDatabase.delete_category', return_value=True)
    @patch('main.Category.UI.show_confirmation_dialog', return_value=True)
    @patch('builtins.print')
    def test_category_delete(self, mock_print, mock_confirm, mock_delete):
        category = Category(name="Work", color="Blue")
        category.id = "CAT-1"
        result = category.delete()
        self.assertTrue(result)
        mock_delete.assert_called_once_with(category)

    @patch('main.Category.UI.show_confirmation_dialog', return_value=False)
    @patch('builtins.print')
    def test_category_delete_cancelled(self, mock_print, mock_confirm):
        category = Category(name="Work", color="Blue")
        category.id = "CAT-1"
        result = category.delete()
        self.assertFalse(result)

    def test_category_delete_no_id(self):
        category = Category(name="Work", color="Blue")
        result = category.delete()
        self.assertFalse(result)

    @patch('main.MockDatabase.save_task', return_value=True)
    def test_category_add_task(self, mock_save):
        category = Category(name="Work", color="Blue")
        category.id = "CAT-1"
        task = Task(name="Task1")
        task.id = "TASK-1"
        result = category.addTask(task)
        self.assertTrue(result)
        self.assertEqual(task.category_id, "CAT-1")

    def test_category_add_task_no_id(self):
        category = Category(name="Work", color="Blue")
        result = category.addTask(Task(name="Task1"))
        self.assertFalse(result)

    def test_category_add_task_invalid_task(self):
        category = Category(name="Work", color="Blue")
        category.id = "CAT-1"
        result = category.addTask(None)
        self.assertFalse(result)

    def test_category_add_task_already_in_category(self):
        category = Category(name="Work", color="Blue")
        category.id = "CAT-1"
        task = Task(name="Task1")
        task.id = "TASK-1"
        task.category_id = "CAT-1"
        result = category.addTask(task)
        self.assertFalse(result)

class TestDatabase(unittest.TestCase):

    @patch('main.Database.MockDatabase.save_task', return_value=True)
    def test_save_task(self, mock_save_task):
        db = Database()
        task = Task(name="Test Task")
        result = db.saveTask(task)
        self.assertTrue(result)
        mock_save_task.assert_called_once_with(task)

    def test_save_task_none(self):
        db = Database()
        result = db.saveTask(None)
        self.assertFalse(result)

    @patch('main.Database.MockDatabase.delete_task', return_value=True)
    def test_delete_task(self, mock_delete_task):
        db = Database()
        task = Task(name="Test Task")
        task.id = "TASK-1"
        result = db.deleteTask(task)
        self.assertTrue(result)
        mock_delete_task.assert_called_once_with(task)

    def test_delete_task_none(self):
        db = Database()
        result = db.deleteTask(None)
        self.assertFalse(result)

    def test_delete_task_no_id(self):
        db = Database()
        task = Task(name="Test Task")
        result = db.deleteTask(task)
        self.assertFalse(result)

    @patch('main.Database.MockDatabase.save_category', return_value=True)
    def test_save_category(self, mock_save_category):
        db = Database()
        category = Category(name="Test Category")
        result = db.saveCategory(category)
        self.assertTrue(result)
        mock_save_category.assert_called_once_with(category)

    def test_save_category_none(self):
        db = Database()
        result = db.saveCategory(None)
        self.assertFalse(result)

    @patch('main.Database.MockDatabase.delete_category', return_value=True)
    def test_delete_category(self, mock_delete_category):
        db = Database()
        category = Category(name="Test Category")
        category.id = "CAT-1"
        result = db.deleteCategory(category)
        self.assertTrue(result)
        mock_delete_category.assert_called_once_with(category)

    def test_delete_category_none(self):
        db = Database()
        result = db.deleteCategory(None)
        self.assertFalse(result)

    def test_delete_category_no_id(self):
        db = Database()
        category = Category(name="Test Category")
        result = db.deleteCategory(category)
        self.assertFalse(result)

    @patch('builtins.print')
    def test_backup(self, mock_print):
        db = Database()
        result = db.backup(location="test_location", name="test_backup")
        self.assertTrue(result)
        mock_print.assert_called()

    def test_backup_validation(self):
        db = Database()
        result1 = db.backup(location="", name="test_backup")
        self.assertFalse(result1)
        result2 = db.backup(location="test_location", name="")
        self.assertFalse(result2)

class TestNote(unittest.TestCase):

    def test_note_creation(self):
        note = Note(content="Test Content")
        self.assertEqual(note.content, "Test Content")

    @patch('main.Note.MockDatabase.save_note', return_value=True)
    @patch('builtins.print')
    def test_note_edit(self, mock_print, mock_save):
        note = Note(content="Old Content")
        note.id = "NOTE-1"
        result = note.edit(newContent="New Content")
        self.assertTrue(result)
        self.assertEqual(note.content, "New Content")
        mock_save.assert_called_once_with(note)

    @patch('main.Note.MockDatabase.save_note', return_value=True)
    def test_note_edit_no_id(self, mock_save):
        note = Note(content="Old Content")
        result = note.edit(newContent="New Content")
        self.assertFalse(result)
        mock_save.assert_not_called()

    @patch('main.Note.MockDatabase.save_note', return_value=True)
    def test_note_edit_empty_content(self, mock_save):
        note = Note(content="Old Content")
        note.id = "NOTE-1"
        result = note.edit(newContent="   ")
        self.assertFalse(result)
        self.assertEqual(note.content, "Old Content")
        mock_save.assert_not_called()

    @patch('main.Note.MockDatabase.delete_note', return_value=True)
    @patch('main.Note.UI.is_note_selected', return_value=True)
    @patch('builtins.print')
    def test_note_delete(self, mock_print, mock_selected, mock_delete):
        note = Note(content="Test Content")
        note.id = "NOTE-1"
        result = note.delete()
        self.assertTrue(result)
        mock_delete.assert_called_once_with(note)

    @patch('main.Note.UI.is_note_selected', return_value=False)
    @patch('builtins.print')
    def test_note_delete_not_selected(self, mock_print, mock_selected):
        note = Note(content="Test Content")
        note.id = "NOTE-1"
        result = note.delete()
        self.assertFalse(result)

    def test_note_delete_no_id(self):
        note = Note(content="Test Content")
        result = note.delete()
        self.assertFalse(result)

class TestPaymentDetails(unittest.TestCase):

    def test_payment_details_creation(self):
        details = PaymentDetails(paymentPerHour=10.0, paymentForCompletion=100.0, isPaid=True, terms="Net 30", paymentNote="Test Note")
        self.assertEqual(details.paymentPerHour, 10.0)
        self.assertEqual(details.paymentNote, "Test Note")

    @patch('main.PaymentDetails.MockDatabase.save_payment_details', return_value=True)
    @patch('builtins.print')
    def test_payment_details_edit(self, mock_print, mock_save):
        details = PaymentDetails(paymentPerHour=10.0)
        details.id = "PAY-1"
        result = details.edit(newPaymentPerHour=15.0, newPaymentForCompletion=150.0, newIsPaid=False, newTerms="Net 60", newPaymentNote="Updated Note")
        self.assertTrue(result)
        self.assertEqual(details.paymentPerHour, 15.0)
        self.assertEqual(details.paymentNote, "Updated Note")
        mock_save.assert_called_once_with(details)

    @patch('main.PaymentDetails.MockDatabase.save_payment_details', return_value=True)
    def test_payment_details_edit_no_id(self, mock_save):
        details = PaymentDetails(paymentPerHour=10.0)
        result = details.edit(newPaymentPerHour=15.0, newPaymentForCompletion=150.0, newIsPaid=False, newTerms="Net 60", newPaymentNote="Updated Note")
        self.assertFalse(result)
        mock_save.assert_not_called()

class TestTask(unittest.TestCase):

    def setUp(self):
        self.task = Task(name="Test Task", description="Test Description", priority="High", dueDate=date(2023, 1, 1), color="Red")
        self.task.id = "TASK-1"

    def test_task_creation(self):
        self.assertEqual(self.task.name, "Test Task")
        self.assertEqual(self.task.color, "Red")

    @patch('main.Task.MockDatabase.save_task', return_value=True)
    @patch('main.Task.MockDatabase.get_category', return_value=True)
    @patch('main.Task.MockDatabase.get_task', return_value=True)
    @patch('builtins.print')
    def test_task_edit(self, mock_print, mock_get_task, mock_get_category, mock_save):
        new_date = Time.Date(year=2024, month=2, day=2)
        result = self.task.edit(newName="New Task", newDescription="New Description", newPriority="Low", newDueDate=new_date, newColor="Blue", newCategoryId="CAT-1", newParentTaskId="TASK-2")
        self.assertTrue(result)
        self.assertEqual(self.task.name, "New Task")
        mock_save.assert_called_once_with(self.task)

    def test_task_edit_no_id(self):
        self.task.id = None
        new_date = Time.Date(year=2024, month=2, day=2)
        result = self.task.edit(newName="New Task", newDescription="New Description", newPriority="Low", newDueDate=new_date, newColor="Blue", newCategoryId="CAT-1", newParentTaskId="TASK-2")
        self.assertFalse(result)

    @patch('main.Task.MockDatabase.get_category', return_value=None)
    def test_task_edit_category_not_found(self, mock_get_category):
        new_date = Time.Date(year=2024, month=2, day=2)
        result = self.task.edit(newName="New Task", newDescription="New Description", newPriority="Low", newDueDate=new_date, newColor="Blue", newCategoryId="CAT-1", newParentTaskId=None)
        mock_get_category.return_value = None
        result = self.task.edit(newName="New Task", newDescription="New Description", newPriority="Low", newDueDate=new_date, newColor="Blue", newCategoryId="NOT_FOUND", newParentTaskId=None)
        self.assertFalse(result)

    @patch('main.Task.MockDatabase.get_task', return_value=None)
    def test_task_edit_parent_task_not_found(self, mock_get_task):
        new_date = Time.Date(year=2024, month=2, day=2)
        result = self.task.edit(newName="New Task", newDescription="New Description", newPriority="Low", newDueDate=new_date, newColor="Blue", newCategoryId=None, newParentTaskId="NOT_FOUND")
        self.assertFalse(result)

    @patch('main.Task.MockDatabase.save_task', return_value=True)
    @patch('main.Task.MockDatabase.get_category', return_value=True)
    def test_task_move_to_category(self, mock_get_category, mock_save):
        result = self.task.move(targetEntityType="Category", targetEntityId="CAT-1")
        self.assertTrue(result)
        self.assertEqual(self.task.category_id, "CAT-1")
        self.assertIsNone(self.task.parent_task_id)
        mock_save.assert_called_once_with(self.task)

    @patch('main.Task.MockDatabase.save_task', return_value=True)
    @patch('main.Task.MockDatabase.get_task', return_value=True)
    def test_task_move_to_task(self, mock_get_task, mock_save):
        result = self.task.move(targetEntityType="Task", targetEntityId="TASK-2")
        self.assertTrue(result)
        self.assertEqual(self.task.parent_task_id, "TASK-2")
        self.assertIsNone(self.task.category_id)
        mock_save.assert_called_once_with(self.task)

    def test_task_move_no_id(self):
        self.task.id = None
        result = self.task.move(targetEntityType="Category", targetEntityId="CAT-1")
        self.assertFalse(result)

    def test_task_move_invalid_type(self):
        result = self.task.move(targetEntityType="Invalid", targetEntityId="ID")
        self.assertFalse(result)

    def test_task_move_empty_id(self):
        result = self.task.move(targetEntityType="Category", targetEntityId="")
        self.assertFalse(result)

    def test_task_move_already_in_category(self):
        self.task.category_id = "CAT-1"
        result = self.task.move(targetEntityType="Category", targetEntityId="CAT-1")
        self.assertFalse(result)

    @patch('main.Task.MockDatabase.get_category', return_value=None)
    def test_task_move_category_not_found(self, mock_get_category):
        result = self.task.move(targetEntityType="Category", targetEntityId="NOT_FOUND")
        self.assertFalse(result)

    @patch('main.Task.UI.show_confirmation_dialog', return_value=True)
    @patch('main.Task.MockDatabase.delete_task', return_value=True)
    @patch('builtins.print')
    def test_task_delete(self, mock_print, mock_delete, mock_confirm):
        result = self.task.delete()
        self.assertTrue(result)
        mock_delete.assert_called_once_with(self.task)

    @patch('main.Task.UI.show_confirmation_dialog', return_value=False)
    @patch('builtins.print')
    def test_task_delete_cancelled(self, mock_print, mock_confirm):
        result = self.task.delete()
        self.assertFalse(result)

    def test_task_delete_no_id(self):
        self.task.id = None
        result = self.task.delete()
        self.assertFalse(result)

    @patch('main.Task.MockDatabase.save_task', return_value=True)
    @patch('builtins.print')
    def test_task_mark_completed(self, mock_print, mock_save):
        result = self.task.markCompleted()
        self.assertTrue(result)

    def test_task_mark_completed_no_id(self):
        self.task.id = None
        result = self.task.markCompleted()
        self.assertFalse(result)

    def test_task_mark_completed_already_completed(self):
        self.task.isCompleted = True
        result = self.task.markCompleted()
        self.assertFalse(result)

    @patch('main.Task.MockDatabase.save_task', return_value=True)
    @patch('builtins.print')
    def test_task_mark_uncompleted(self, mock_print, mock_save):
        self.task.isCompleted = True
        result = self.task.markUncompleted()
        self.assertTrue(result)

    def test_task_mark_uncompleted_no_id(self):
        self.task.id = None
        result = self.task.markUncompleted()
        self.assertFalse(result)

    def test_task_mark_uncompleted_already_uncompleted(self):
        self.task.isCompleted = False
        result = self.task.markUncompleted()
        self.assertFalse(result)

    @patch('main.Task.Timer.start', return_value=True)
    @patch('main.Task.MockDatabase.save_timer', return_value=True)
    @patch('builtins.print')
    def test_task_start_timer(self, mock_print, mock_save_timer, mock_timer_start):
        self.task.timer = Timer()
        result = self.task.startTimer()
        self.assertTrue(result)
        mock_timer_start.assert_called_once()
        mock_save_timer.assert_called_once_with(self.task.timer)

    def test_task_start_timer_no_id(self):
        self.task.id = None
        self.task.timer = Timer()
        result = self.task.startTimer()
        self.assertFalse(result)

    def test_task_start_timer_no_timer(self):
        self.task.timer = None
        result = self.task.startTimer()
        self.assertFalse(result)

    @patch('main.Task.Timer.pause', return_value=True)
    @patch('main.Task.MockDatabase.save_timer', return_value=True)
    @patch('builtins.print')
    def test_task_pause_timer(self, mock_print, mock_save_timer, mock_timer_pause):
        self.task.timer = Timer()
        result = self.task.pauseTimer()
        self.assertTrue(result)

    def test_task_pause_timer_no_id(self):
        self.task.id = None
        self.task.timer = Timer()
        result = self.task.pauseTimer()
        self.assertFalse(result)

    def test_task_pause_timer_no_timer(self):
        self.task.timer = None
        result = self.task.pauseTimer()
        self.assertFalse(result)

    @patch('main.Task.Timer.reset', return_value=True)
    @patch('main.Task.MockDatabase.save_timer', return_value=True)
    @patch('builtins.print')
    def test_task_reset_timer(self, mock_print, mock_save_timer, mock_timer_reset):
        self.task.timer = Timer()
        result = self.task.resetTimer()
        self.assertTrue(result)
        mock_timer_reset.assert_called_once()
        mock_save_timer.assert_called_once_with(self.task.timer)

    def test_task_reset_timer_no_id(self):
        self.task.id = None
        self.task.timer = Timer()
        result = self.task.resetTimer()
        self.assertFalse(result)

    def test_task_reset_timer_no_timer(self):
        self.task.timer = None
        result = self.task.resetTimer()
        self.assertFalse(result)

    @patch('main.Task.MockDatabase.get_subtasks')
    def test_sum_subtasks_timers(self, mock_get_subtasks):
        self.task.id = "PARENT-1"
        self.task.name = "Parent Task"
        self.task.timer = Timer()

        # Define dummy subtasks with timers
        class MockTimer:
            @property
            def total_elapsed_time(self):
                return datetime.timedelta(minutes=30)
        class MockSubtask:
            def __init__(self, timer):
                self.timer = timer
        subtask1 = MockSubtask(MockTimer())
        subtask2 = MockSubtask(MockTimer())
        mock_get_subtasks.return_value = [subtask1, subtask2]

        result = self.task.sumSubtasksTimers()
        self.assertIsInstance(result, Time)
        self.assertEqual(str(result), "01:00:00")

    def test_sum_subtasks_timers_no_id(self):
        self.task.id = None
        self.task.timer = Timer()
        result = self.task.sumSubtasksTimers()
        self.assertIsInstance(result, Time)
        self.assertEqual(str(result), "00:00:00")

    @patch('main.Task.MockDatabase.get_subtasks', return_value=[])
    @patch('builtins.print')
    def test_sum_subtasks_timers_no_subtasks(self, mock_print, mock_get_subtasks):
        self.task.id = "TASK-1"
        self.task.name = "Test Task"
        self.task.timer = Timer()
        result = self.task.sumSubtasksTimers()
        self.assertIsInstance(result, Time)
        self.assertEqual(str(result), "00:00:00")

    @patch('main.Task.MockDatabase.get_subtasks')
    def test_sum_subtasks_payments(self, mock_get_subtasks):
        self.task.id = "PARENT-1"
        self.task.name = "Parent Task"
        self.task.paymentDetails = PaymentDetails()

        class MockPaymentDetails:
            @property
            def total_payment(self):
                return 100.0
        class MockSubtask:
            def __init__(self, payment_details):
                self.paymentDetails = payment_details
        subtask1 = MockSubtask(MockPaymentDetails())
        subtask2 = MockSubtask(MockPaymentDetails())
        mock_get_subtasks.return_value = [subtask1, subtask2]

        result = self.task.sumSubtasksPayments()
        self.assertEqual(result, 200.0)
        self.assertEqual(self.task.paymentDetails.paymentForCompletion, 200.0)

    def test_sum_subtasks_payments_no_id(self):
        self.task.id = None
        result = self.task.sumSubtasksPayments()
        self.assertEqual(result, 0.0)

    @patch('main.Task.MockDatabase.get_subtasks', return_value=[])
    @patch('builtins.print')
    def test_sum_subtasks_payments_no_subtasks(self, mock_print, mock_get_subtasks):
        self.task.id = "TASK-1"
        self.task.name = "Test Task"
        self.task.paymentDetails = PaymentDetails()
        result = self.task.sumSubtasksPayments()
        self.assertEqual(result, 0.0)

class TestTimer(unittest.TestCase):

    def test_timer_creation(self):
        timer = Timer(currentTime=datetime.time(10, 30, 0))
        self.assertEqual(timer.currentTime.hour, 10)

    @patch('main.Timer.Time.start')
    @patch('main.Timer.MockDatabase.save_timer', return_value=True)
    @patch('builtins.print')
    def test_timer_start(self, mock_print, mock_save, mock_time_start):
        timer = Timer()
        timer.id = "TIMER-1"
        result = timer.start()
        self.assertTrue(result)
        mock_time_start.assert_called_once()
        mock_save.assert_called_once_with(timer)

    @patch('main.Timer.Time.pause')
    @patch('main.Timer.MockDatabase.save_timer', return_value=True)
    @patch('builtins.print')
    def test_timer_pause(self, mock_print, mock_save, mock_time_pause):
        timer = Timer()
        timer.currentTime.is_running = True
        timer._start_time = datetime.datetime.now() - timedelta(seconds=10)
        timer.id = "TIMER-1"
        result = timer.pause()
        self.assertTrue(result)
        mock_time_pause.assert_called_once()

    def test_timer_pause_already_paused(self):
        timer = Timer()
        result = timer.pause()
        self.assertFalse(result)

    @patch('main.Timer.Time.reset')
    @patch('main.Timer.MockDatabase.save_timer', return_value=True)
    @patch('builtins.print')
    def test_timer_reset(self, mock_print, mock_save, mock_time_reset):
        timer = Timer()
        timer.id = "TIMER-1"
        result = timer.reset()
        self.assertTrue(result)
        mock_time_reset.assert_called_once()
        mock_save.assert_called_once_with(timer)

class TestTime(unittest.TestCase):
    def test_time_creation_from_hm(self):
        time = Time(hour=10, minute=30)
        self.assertEqual(str(time), '10:30:00')

    def test_time_creation_from_timedelta(self):
        delta = timedelta(hours=1, minutes=15, seconds=30)
        time = Time(from_timedelta=delta)
        self.assertEqual(str(time), '01:15:30')
    def test_time_creation_from_ymd(self):
        time = Time(year=2024, month=1, day=1)
        self.assertEqual(str(time.date), "2024-01-01")
    def test_time_get_total_seconds(self):
        time = Time(hour=1, minute=0, second=30)
        self.assertEqual(time.get_total_seconds(), 3630)
    
    def test_time_add_time_timedelta(self):
        time1 = Time(hour=1, minute=30)
        delta = timedelta(minutes=15)
        time1.add_time(delta)
        self.assertEqual(str(time1), "01:45:00")
    
    def test_time_add_time_time_object(self):
        time1 = Time(hour=1)
        time2 = Time(minute=30)
        time1.add_time(time2)
        self.assertEqual(str(time1), "01:30:00")