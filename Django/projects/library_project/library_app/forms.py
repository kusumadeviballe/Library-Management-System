from django import forms
from .models import Member, Book, BorrowRecord

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = '__all__'

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'

class BorrowForm(forms.ModelForm):
    class Meta:
        model = BorrowRecord
        fields = '__all__'
