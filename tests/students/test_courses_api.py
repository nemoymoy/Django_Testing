import pytest
from students.models import Course
from django.urls import reverse
from rest_framework.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT

def test_example():
    assert True, "Just test example"

@pytest.mark.django_db
def test_course_retrieve(client, course_factory, url):
    target_course = course_factory(_quantity=1)
    course_id = target_course[0].id
    course_name = target_course[0].name
    response = client.get(url + f"{course_id}/")
    assert response.status_code == HTTP_200_OK
    response_json = response.json()
    assert response_json.get('id') == course_id
    assert response_json.get('name') == course_name

@pytest.mark.django_db
def test_courses_list(client, course_factory, url):
    _course = course_factory(_quantity=3)
    response = client.get(url)
    assert response.status_code == HTTP_200_OK
    response_json = response.json()
    assert len(response_json) == 3

@pytest.mark.django_db
def test_filter_id(client, course_factory, url):
    course = course_factory(_quantity=5)
    response = client.get(url, {"id": course[4].id})
    assert response.status_code == HTTP_200_OK
    response_json = response.json()
    assert response_json[0]["id"] == course[4].id

@pytest.mark.django_db
def test_filter_name(client, course_factory, url):
    course = course_factory(_quantity=5)
    response = client.get(url, {"name": course[4].name})
    assert response.status_code == HTTP_200_OK
    response_json = response.json()
    assert response_json[0]["name"] == course[4].name

@pytest.mark.django_db
def test_create_course(client, url):
    course_name = "Python"
    data = {"name": course_name}
    response = client.post(url, data)
    assert response.status_code == HTTP_201_CREATED
    response_json = response.json()
    assert course_name == response_json["name"]

@pytest.mark.django_db
def test_update_course(client, course_factory):
    old_name = course_factory(name="Java")
    url = reverse("courses-detail", args=(old_name.id, ))
    new_name = "Python"
    data = {"name": new_name}
    response = client.patch(url, data)
    assert response.status_code == HTTP_200_OK
    response_json = response.json()
    assert new_name == response_json["name"]

@pytest.mark.django_db
def test_delete_course(client, course_factory):
    course = course_factory(name="C++")
    url = reverse("courses-detail", args=(course.id, ))
    response = client.delete(url)
    assert response.status_code == HTTP_204_NO_CONTENT
    assert len(Course.objects.filter(name="C++")) == 0