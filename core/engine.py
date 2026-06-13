# library_project/core/engine.py

# ایمپورت کردن کلاس‌هایی که در فایل‌های دیگر همین پوشه ساختیم
from .exceptions import LimitReachedError, ItemNotFoundError, AccessDeniedError
from .models import BorrowRecord

class Catalog:
    def __init__(self):
        self._items = {}

    def add(self, item):
        self._items[item.id] = item

    def __getitem__(self, item_id):
        return self._items.get(item_id)

class Library:
    def __init__(self):
        self.catalog = Catalog()
        self.users = {}
        self.active_borrows = {}

    def add_user(self, user):
        self.users[user.id] = user

    def add_item(self, item, admin_user):
        if not admin_user.is_admin:
            raise AccessDeniedError("Only admins can add items.")
        self.catalog.add(item)

    def borrow_item(self, user_id, item_id):
        user = self.users.get(user_id)
        item = self.catalog[item_id]

        if not user or not item:
            raise ItemNotFoundError("User or Item not found.")

        if item.consumes_capacity and not user.can_borrow_physical():
            raise LimitReachedError("User has reached physical borrow limit.")

        item.borrow(user.id)
        
        if item.consumes_capacity:
            user.borrowed_items.add(item.id)
        else:
            user.digital_items.add(item.id)

        record = BorrowRecord(user, item)
        
        if item.consumes_capacity:
            self.active_borrows[item.id] = record
            
        return record

    def return_item(self, user_id, item_id):
        user = self.users.get(user_id)
        item = self.catalog[item_id]
        
        if not user or not item:
            raise ItemNotFoundError("User or Item not found.")
            
        if not item.consumes_capacity:
            raise ValueError("Digital items do not need to be returned.")

        item.return_item()
        user.borrowed_items.remove(item.id)

        record = self.active_borrows.pop(item.id, None)
        if record:
            record.mark_returned()
        return record