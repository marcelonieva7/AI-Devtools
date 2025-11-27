from django.test import TestCase
from django.urls import reverse
from .models import Todo

class TodoModelTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        Todo.objects.create(title='first todo', description='a description here')

    def test_title_content(self):
        todo = Todo.objects.get(id=1)
        expected_object_name = f'{todo.title}'
        self.assertEquals(expected_object_name, 'first todo')

    def test_description_content(self):
        todo = Todo.objects.get(id=1)
        expected_object_name = f'{todo.description}'
        self.assertEquals(expected_object_name, 'a description here')

class TodoViewTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        Todo.objects.create(title='Test Todo', description='This is a test todo.')

    def test_todo_list_view(self):
        response = self.client.get(reverse('todo_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Todo')
        self.assertTemplateUsed(response, 'todos/todo_list.html')

    def test_todo_detail_view(self):
        todo = Todo.objects.get(id=1)
        response = self.client.get(reverse('todo_detail', args=[todo.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Todo')
        self.assertTemplateUsed(response, 'todos/todo_detail.html')

    def test_todo_detail_view_not_found(self):
        response = self.client.get(reverse('todo_detail', args=[999]))
        self.assertEqual(response.status_code, 404)

    def test_todo_create_view(self):
        response = self.client.post(reverse('todo_create'), {
            'title': 'New Todo',
            'description': 'A new description',
            'completed': False,
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Todo.objects.last().title, 'New Todo')

    def test_todo_update_view(self):
        todo = Todo.objects.get(id=1)
        response = self.client.post(reverse('todo_update', args=[todo.id]), {
            'title': 'Updated Todo',
            'description': 'An updated description',
            'completed': True,
        })
        self.assertEqual(response.status_code, 302)
        todo.refresh_from_db()
        self.assertEqual(todo.title, 'Updated Todo')
        self.assertTrue(todo.completed)

    def test_todo_delete_view(self):
        todo = Todo.objects.get(id=1)
        response = self.client.post(reverse('todo_delete', args=[todo.id]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Todo.objects.count(), 0)
