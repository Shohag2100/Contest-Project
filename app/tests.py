# app/tests.py
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth.models import User
from .models import Contest

class ContestAPITest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client.force_authenticate(user=self.user)

    def test_create_contest(self):
        data = {'name': 'Halloween Party', 'description': 'Best costume contest', 'start_date': '2025-10-01', 'end_date': '2025-10-31'}
        response = self.client.post('/api/auth/contests/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_get_contests(self):
        response = self.client.get('/api/auth/contests/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
