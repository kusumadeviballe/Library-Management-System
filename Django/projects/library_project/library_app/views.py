from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Member, BorrowRecord
from .forms import BookForm, MemberForm, BorrowForm

# ---------------------- HOME ----------------------
def home(request):
    return render(request, 'library_app/home.html')

# ---------------------- BOOKS ----------------------
def book_list(request):
    books = Book.objects.all()
    return render(request, 'library_app/book_list.html', {'books': books})

def book_add(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'library_app/book_form.html', {'form': form})

# ---------------------- MEMBERS ----------------------
def member_list(request):
    members = Member.objects.all()
    return render(request, 'library_app/member_list.html', {'members': members})

def member_add(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = MemberForm()
    return render(request, 'library_app/member_form.html', {'form': form})

# ---------------------- BORROW RECORDS ----------------------
def borrow_list(request):
    records = BorrowRecord.objects.select_related('member', 'book')
    return render(request, 'library_app/borrow_list.html', {'records': records})

def borrow_add(request):
    # Get all books and members
    books = Book.objects.all()
    members = Member.objects.all()

    # Show error if no books or members exist
    if not books.exists() or not members.exists():
        return render(request, 'library_app/borrow_form.html', {
            'form': None,
            'error': 'You must have at least one book and one member to add a borrow record.'
        })

    if request.method == 'POST':
        form = BorrowForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            # Safety: ensure available_copies is set
            if record.book.available_copies is None:
                record.book.available_copies = record.book.total_copies
            if record.book.available_copies > 0:
                record.book.available_copies -= 1
                record.book.save()
                record.save()
                return redirect('borrow_list')
            else:
                form.add_error('book', 'No available copies for this book.')
    else:
        form = BorrowForm()

    return render(request, 'library_app/borrow_form.html', {'form': form})

