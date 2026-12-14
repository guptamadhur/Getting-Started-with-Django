from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from .models import Book

class Another(View):
    def get(self, request):
        from django.utils.html import format_html_join

        return HttpResponse(format_html_join(
            "", "We have {} books with ID {}<br>",
            Book.objects.values_list("title", "id"),
        ))

def first(request):
    return HttpResponse('First Message from Views')

def htmlFirst(request):
    books = Book.objects.all()
    return render(request, 'first_temp.html', {'books': books})