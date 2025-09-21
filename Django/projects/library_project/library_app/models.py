from django.db import models
from django.utils import timezone

# ---------------------- MEMBER ----------------------
class Member(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    join_date = models.DateField(default=timezone.now)

    def __str__(self):
        return self.name

# ---------------------- BOOK ----------------------
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)
    total_copies = models.PositiveIntegerField()
    available_copies = models.PositiveIntegerField(blank=True, null=True)  # allow blank for migration

    def save(self, *args, **kwargs):
        # Automatically set available_copies to total_copies if not provided
        if self.available_copies is None:
            self.available_copies = self.total_copies
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} by {self.author}"

# ---------------------- BORROW RECORD ----------------------
class BorrowRecord(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrow_date = models.DateField(default=timezone.now)
    return_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.member} borrowed {self.book}"
