from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Post


class PostTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user_author = get_user_model().objects.create_user(
            username="author_user",
            email="author@test.com",
            password="testpass"
        )
        cls.user_other = get_user_model().objects.create_user(
            username="other_user",
            email="other@test.com",
            password="testpass"
        )
        cls.post = Post.objects.create(
            title="Título de Prueba",
            body="Contenido de prueba.",
            author=cls.user_author
        )

    def test_post_createview_success(self):
        self.client.login(username="author_user", password="testpass")
        response = self.client.post(
            reverse("post_new"),
            {"title": "Nuevo Post", "body": "Contenido nuevo"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Post.objects.last().title, "Nuevo Post")

    def test_post_updateview_authorized(self):
        self.client.login(username="author_user", password="testpass")
        response = self.client.post(
            reverse("post_edit", kwargs={"pk": self.post.pk}),
            {"title": "Título Editado", "body": "Contenido actualizado"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Post.objects.get(pk=self.post.pk).title, "Título Editado")

    def test_post_update_unauthorized(self):
        self.client.login(username="other_user", password="testpass")
        response = self.client.post(
            reverse("post_edit", kwargs={"pk": self.post.pk}),
            {"title": "Edición no autorizada", "body": "Contenido no autorizado"},
        )
        self.assertEqual(response.status_code, 403)
        self.assertEqual(Post.objects.get(pk=self.post.pk).title, "Título de Prueba")

    def test_post_deleteview(self):
        self.client.login(username="author_user", password="testpass")
        response = self.client.post(reverse("post_delete", kwargs={"pk": self.post.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Post.objects.count(), 0)
