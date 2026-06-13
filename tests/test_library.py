import unittest
from datetime import datetime, timezone, timedelta
from core.models import User, AdminUser, Book, EBook
from core.engine import Library
from core.exceptions import LimitReachedError

class TestLibrarySystem(unittest.TestCase):
    def setUp(self):
        # این متد قبل از اجرای هر تست به صورت خودکار اجرا می‌شود
        self.library = Library()
        self.admin = AdminUser("Admin")
        self.user = User("Standard User", max_items=1) # ظرفیت فیزیکی فقط ۱ کتاب
        
        self.library.add_user(self.admin)
        self.library.add_user(self.user)

    def test_borrow_physical_limit(self):
        book1 = Book("Python 101", "Author A")
        book2 = Book("Clean Code", "Author B")
        self.library.add_item(book1, self.admin)
        self.library.add_item(book2, self.admin)

        # امانت اول باید موفق باشد
        self.library.borrow_item(self.user.id, book1.id)
        
        # امانت دوم باید خطا بدهد چون ظرفیت پر است
        with self.assertRaises(LimitReachedError):
            self.library.borrow_item(self.user.id, book2.id)

    def test_ebook_does_not_consume_capacity(self):
        book1 = Book("Python 101", "Author A")
        ebook1 = EBook("Advanced Python", "Author C")
        self.library.add_item(book1, self.admin)
        self.library.add_item(ebook1, self.admin)

        # کاربر ای‌بوک را می‌گیرد (ظرفیت اشغال نمی‌شود)
        self.library.borrow_item(self.user.id, ebook1.id)
        
        # حالا می‌تواند کتاب فیزیکی را هم بگیرد چون ظرفیتش هنوز خالی است
        self.library.borrow_item(self.user.id, book1.id)
        self.assertIn(book1.id, self.user.borrowed_items)
        self.assertIn(ebook1.id, self.user.digital_items)

    def test_penalty_fee_calculation(self):
        book1 = Book("Design Patterns", "GoF")
        self.library.add_item(book1, self.admin)
        
        record = self.library.borrow_item(self.user.id, book1.id)
        
        # شبیه‌سازی تاخیر: تاریخ مجاز بازگشت را به ۳ روز پیش تغییر می‌دهیم
        record.due_date = datetime.now(timezone.utc) - timedelta(days=3)
        
        returned_record = self.library.return_item(self.user.id, book1.id)
        
        # جریمه باید ۳ دلار باشد (۳ روز تاخیر * نرخ ۱ دلار)
        self.assertEqual(returned_record.penalty_fee, 3.0)

if __name__ == '__main__':
    unittest.main()