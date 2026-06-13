from datetime import datetime, timezone, timedelta
from enum import Enum, auto
from abc import ABC, abstractmethod
import uuid

# اتصال به فایل ارورها در همین پوشه
from .exceptions import ItemNotAvailableError

class ItemStatus(Enum):
    AVAILABLE = auto()
    BORROWED = auto()
    RESERVED = auto()

class LibraryItem(ABC):
    def __init__(self, title, creator):
        self.id = str(uuid.uuid4())
        self.title = title
        self.creator = creator
        self.consumes_capacity = True
        self.penalty_rate = 0.0
    
    @abstractmethod
    def borrow(self, user_id):
        pass

    @abstractmethod
    def return_item(self):
        pass

class PhysicalItem(LibraryItem):
    def __init__(self, title, creator, penalty_rate):
        super().__init__(title, creator)
        self.status = ItemStatus.AVAILABLE
        self.reserved_by = None
        self.penalty_rate = penalty_rate

    def borrow(self, user_id):
        if self.status == ItemStatus.BORROWED:
            raise ItemNotAvailableError(f"'{self.title}' is already borrowed.")
        if self.status == ItemStatus.RESERVED and self.reserved_by != user_id:
            raise ItemNotAvailableError(f"'{self.title}' is reserved by someone else.")
        
        self.status = ItemStatus.BORROWED
        self.reserved_by = None

    def return_item(self):
        self.status = ItemStatus.AVAILABLE if not self.reserved_by else ItemStatus.RESERVED

class Book(PhysicalItem):
    def __init__(self, title, author):
        super().__init__(title, author, penalty_rate=1.0)

class EBook(LibraryItem):
    def __init__(self, title, author):
        super().__init__(title, author)
        self.consumes_capacity = False

    def borrow(self, user_id):
        pass

    def return_item(self):
        pass

class User:
    def __init__(self, name, max_items=2):
        self.id = str(uuid.uuid4())
        self.name = name
        self.max_items = max_items
        self.borrowed_items = set()
        self.digital_items = set()
        self.is_admin = False

    def can_borrow_physical(self):
        return len(self.borrowed_items) < self.max_items

class AdminUser(User):
    def __init__(self, name):
        super().__init__(name, max_items=float("inf"))
        self.is_admin = True

class BorrowRecord:
    def __init__(self, user, item, duration_days=14):
        self.user_id = user.id
        self.item_id = item.id
        self.borrow_date = datetime.now(timezone.utc)
        self.due_date = self.borrow_date + timedelta(days=duration_days)
        self.return_date = None
        self.penalty_rate = getattr(item, 'penalty_rate', 0)

    def mark_returned(self):
        self.return_date = datetime.now(timezone.utc)

    @property
    def penalty_fee(self):
        if self.penalty_rate <= 0:
            return 0
        end_date = self.return_date or datetime.now(timezone.utc)
        if end_date > self.due_date:
            delay_days = (end_date - self.due_date).days
            return delay_days * self.penalty_rate
        return 0