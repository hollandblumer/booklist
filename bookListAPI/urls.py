from django.urls import path
from .views import books

urlpatterns = [
    path("books/", books),   # NOTE: only the function view; no BookList import
]
