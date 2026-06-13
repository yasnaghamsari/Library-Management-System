# library_project/main.py

# ایمپورت کردن موجودیت‌ها و موتور اصلی از پکیج core
from core.models import User, AdminUser, Book, EBook
from core.engine import Library

def main():
    print("🚀 Initializing Library System...")
    lib = Library()

    # ۱. ساخت کاربران
    admin = AdminUser("Alice")
    user = User("Bob")
    lib.add_user(admin)
    lib.add_user(user)
    print("👥 Users created.")

    # ۲. ساخت کتاب‌ها
    book1 = Book("Design Patterns", "GoF")
    ebook1 = EBook("Deep Learning", "Ian Goodfellow")
    
    # ۳. ادمین کتاب‌ها را به سیستم اضافه می‌کند
    lib.add_item(book1, admin)
    lib.add_item(ebook1, admin)
    print("✅ Books added to catalog.")

    print("-" * 30)

    # ۴. کاربر امانت می‌گیرد (هم فیزیکی، هم دیجیتال)
    lib.borrow_item(user.id, book1.id)
    lib.borrow_item(user.id, ebook1.id)
    print(f"📥 {user.name} borrowed:\n   - {book1.title} (Physical)\n   - {ebook1.title} (Digital)")
    
    print("-" * 30)

    # ۵. پس دادن کتاب فیزیکی
    returned_record = lib.return_item(user.id, book1.id)
    print(f"📤 {user.name} returned: {book1.title}")
    
    # ۶. بررسی جریمه (که اینجا صفر است چون تازه امانت گرفته شده)
    if returned_record.penalty_fee > 0:
        print(f"⚠️ Penalty Fee: ${returned_record.penalty_fee}")
    else:
        print("✨ Returned on time! No penalty.")

if __name__ == "__main__":
    main()