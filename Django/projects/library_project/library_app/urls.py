from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Books
    path('books/', views.book_list, name='book_list'),
    path('books/add/', views.book_add, name='book_add'),

    # Members
    path('members/', views.member_list, name='member_list'),
    path('members/add/', views.member_add, name='member_add'),

    # Borrow Records
    path('borrow/', views.borrow_list, name='borrow_list'),
    path('borrow/add/', views.borrow_add, name='borrow_add'),
]
