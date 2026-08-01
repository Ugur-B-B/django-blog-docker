
# Create your tests here.
from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post, Category, ContactMessage


class CategoryModelTest(TestCase):
    def test_category_creation(self):
        category = Category.objects.create(name="Technology", icon="fa-solid fa-microchip")
        self.assertEqual(category.name, "Technology")
        self.assertEqual(str(category), "Technology")


class PostModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.category = Category.objects.create(name="Travel", icon="fa-solid fa-plane")

    def test_post_creation(self):
        post = Post.objects.create(
            title="Test Post",
            content="This is test content.",
            author=self.user,
            category=self.category,
        )
        self.assertEqual(post.title, "Test Post")
        self.assertEqual(post.author.username, "testuser")
        self.assertEqual(post.category.name, "Travel")

    def test_post_str_method(self):
        post = Post.objects.create(
            title="My Title",
            content="Content here.",
            author=self.user,
        )
        self.assertEqual(str(post), "My Title")


class PageLoadTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.category = Category.objects.create(name="Tech", icon="fa-solid fa-microchip")
        self.post = Post.objects.create(
            title="Sample Post",
            content="Sample content.",
            author=self.user,
            category=self.category,
        )

    def test_homepage_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_about_page_loads(self):
        response = self.client.get("/about/")
        self.assertEqual(response.status_code, 200)

    def test_blog_page_loads(self):
        response = self.client.get("/blog/")
        self.assertEqual(response.status_code, 200)

    def test_contact_page_loads(self):
        response = self.client.get("/contact/")
        self.assertEqual(response.status_code, 200)

    def test_post_detail_loads(self):
        response = self.client.get(f"/post/{self.post.pk}/")
        self.assertEqual(response.status_code, 200)


class ContactFormTest(TestCase):
    def test_contact_form_saves_message(self):
        self.client.post("/contact/", {
            "name": "Berk",
            "email": "berk@example.com",
            "subject": "Test Subject",
            "message": "This is a test message.",
        })
        self.assertEqual(ContactMessage.objects.count(), 1)
        message = ContactMessage.objects.first()
        self.assertEqual(message.name, "Berk")
        self.assertEqual(message.email, "berk@example.com")