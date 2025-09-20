import pytest
from rest_framework.test import APIClient
from model_bakery import baker
from django.urls import reverse

@pytest.fixture
def client():
    return APIClient()

@pytest.fixture
def url():
    url = reverse("courses-list")
    return url

@pytest.fixture
def course_factory():
    def factory(**kwargs):
        return baker.make('Course', **kwargs)
    return factory

@pytest.fixture
def student_factory():
    def factory(**kwargs):
        return baker.make('Student', **kwargs)
    return factory