from django.test import TestCase

from .models import Book


class ViewTests(TestCase):
    def test_first_message(self):
        self.assertContains(self.client.get("/demo/first/"), "First Message from Views")

    def test_book_views_refresh_and_escape_titles(self):
        self.assertEqual(self.client.get("/demo/another/").content, b"")
        book = Book.objects.create(title="A & B")
        for url in ("/demo/another/", "/demo/html/"):
            self.assertContains(self.client.get(url), "A &amp; B")
        book.delete()
        self.assertEqual(self.client.get("/demo/another/").content, b"")
