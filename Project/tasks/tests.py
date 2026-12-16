from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskManagementTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='alex', password='Strong-pass-123')
        self.other_user = User.objects.create_user(
            username='sam',
            password='Another-pass-123',
        )
        self.task = Task.objects.create(
            user=self.user,
            title='Prepare presentation',
            description='Draft slides',
        )

    def test_task_list_requires_login(self):
        response = self.client.get(reverse('tasks:list'))
        self.assertRedirects(
            response,
            f'{reverse("login")}?next={reverse("tasks:list")}',
        )

    def test_auth_and_task_pages_render(self):
        self.assertEqual(self.client.get(reverse('login')).status_code, 200)
        self.assertEqual(self.client.get(reverse('register')).status_code, 200)

        self.client.force_login(self.user)
        response = self.client.get(reverse('tasks:list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Prepare presentation')
        self.assertEqual(response.context['pending_count'], 1)
        self.assertEqual(self.client.get(reverse('tasks:create')).status_code, 200)
        self.assertEqual(
            self.client.get(reverse('tasks:update', args=[self.task.id])).status_code,
            200,
        )
        self.assertEqual(
            self.client.get(reverse('tasks:delete', args=[self.task.id])).status_code,
            200,
        )

    def test_user_can_create_edit_and_delete_own_task(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('tasks:create'),
            {'title': 'Review notes', 'description': '', 'due_date': '', 'completed': ''},
        )
        self.assertRedirects(response, reverse('tasks:list'))
        created_task = Task.objects.get(title='Review notes')
        self.assertEqual(created_task.user, self.user)

        response = self.client.post(
            reverse('tasks:update', args=[created_task.id]),
            {
                'title': 'Review updated notes',
                'description': 'Add summary',
                'due_date': '',
                'completed': 'on',
            },
        )
        self.assertRedirects(response, reverse('tasks:list'))
        created_task.refresh_from_db()
        self.assertEqual(created_task.title, 'Review updated notes')
        self.assertTrue(created_task.completed)

        response = self.client.post(reverse('tasks:delete', args=[created_task.id]))
        self.assertRedirects(response, reverse('tasks:list'))
        self.assertFalse(Task.objects.filter(id=created_task.id).exists())

    def test_user_cannot_view_or_change_another_users_task(self):
        self.client.force_login(self.other_user)

        response = self.client.get(reverse('tasks:update', args=[self.task.id]))

        self.assertEqual(response.status_code, 404)
        response = self.client.post(
            reverse('tasks:delete', args=[self.task.id]),
        )
        self.assertEqual(response.status_code, 404)
        self.assertTrue(Task.objects.filter(id=self.task.id).exists())

    def test_registration_logs_user_in(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'newuser',
                'email': 'newuser@example.com',
                'password1': 'Safe-password-456!',
                'password2': 'Safe-password-456!',
            },
        )

        self.assertRedirects(response, reverse('tasks:list'))
        self.assertTrue(
            User.objects.filter(username='newuser').exists(),
        )
        self.assertIn('_auth_user_id', self.client.session)

    def test_logout_requires_post_and_clears_session(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 405)

        response = self.client.post(reverse('logout'))
        self.assertRedirects(response, reverse('login'))
        self.assertNotIn('_auth_user_id', self.client.session)
