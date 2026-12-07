from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Category,Course
class CatalogTests(TestCase):
    def setUp(self):
        cat=Category.objects.create(name='Test',slug='test')
        self.course=Course.objects.create(category=cat,title='Visible course',slug='visible',summary='Summary',description='Description',program='One\nTwo',status='published',featured=True)
        self.draft=Course.objects.create(category=cat,title='Secret draft',slug='secret',summary='Summary',description='Description',program='One')
    def test_public_pages(self):
        for url in ['/', '/courses/', '/courses/visible/']:
            self.assertContains(self.client.get(url),'Visible course')
        self.assertNotContains(self.client.get('/courses/'),'Secret draft')
        self.assertEqual(self.client.get('/courses/secret/').status_code,404)
    def test_api_and_publish(self):
        self.assertEqual(len(self.client.get('/api/courses/').json()['courses']),1)
        self.assertEqual(self.client.get('/api/courses/secret/').status_code,404)
        self.draft.status='published';self.draft.save()
        self.assertContains(self.client.get('/courses/'),'Secret draft')
    def test_admin(self):
        self.assertEqual(self.client.get('/admin/').status_code,302)
        user=get_user_model().objects.create_superuser('owner','owner@example.test','local-test-password-123')
        self.client.force_login(user)
        self.assertEqual(self.client.get(reverse('admin:catalog_course_add')).status_code,200)
    def test_search(self):
        self.assertContains(self.client.get('/courses/?q=Visible'),'Visible course')
        self.assertNotContains(self.client.get('/courses/?q=missing'),'Visible course')
