

from django.urls import reverse
import pytest

from blog.models import Post, User

@pytest.fixture
def user(db):
    return User.objects.create_user(
        username="testuser",
        password="password123"
    )

@pytest.fixture
def user_two(db):
    return User.objects.create_user(
        username="testuser2",
        password="password123"
    )

@pytest.fixture
def post(db, user):
    return Post.objects.create(
        title="testpost",
        content="testcontent",
        author=user
    )


@pytest.fixture
def auth_client(client, user):
    client.login(username="testuser", password="password123")
    return client

@pytest.fixture
def auth_client_two(client, user_two):
    client.login(username="testuser2", password="password123")
    return client

def test_get_home(client):
    url = reverse("home")

    response = client.get(url)

    assert response.status_code == 200

@pytest.mark.django_db
def test_create_post_when_signed_in(auth_client):
    url = reverse("post_create")

    response = auth_client.post(url, {
        "title": "new post",
        "content": "new content"
    })

    assert response.status_code == 302
    assert response.url == reverse("post_list")
    assert Post.objects.count() == 1

@pytest.mark.django_db
def test_create_post_when_not_signed_in(client):
    url = reverse("post_create")

    response = client.post(url, {
        "title": "new post",
        "content": "new content"
    })

    assert response.status_code == 302
    assert response.url == f"{reverse("login")}?next={url}"
    assert Post.objects.count() == 0

@pytest.mark.django_db
def test_post_list(client):
    url = reverse("post_list")

    response = client.get(url)

    assert response.status_code == 200

@pytest.mark.django_db
def test_post_update_when_authorised(auth_client, post):
    url = reverse("post_update", args=[post.id])

    response = auth_client.post(url, {
        "title": "updated title",
        "content": "updated content"
    })

    post.refresh_from_db()

    assert response.status_code == 302
    assert response.url == f"{reverse("post_detail", args=[post.id])}"
    assert post.title == "updated title"

@pytest.mark.django_db
def test_post_update_when_not_authorised(auth_client_two, post):
    url = reverse("post_update", args=[post.id])

    response = auth_client_two.post(url, {
        "title": "updated title",
        "content": "updated content"
    })

    post.refresh_from_db()

    assert response.status_code == 404


@pytest.mark.django_db
def test_post_delete_when_authorised(auth_client, post):
    url = reverse("post_delete", args=[post.id])

    response = auth_client.post(url)

    assert response.status_code == 302
    assert response.url == f"{reverse("post_list")}"
    assert not Post.objects.filter(id=post.id).exists()

@pytest.mark.django_db
def test_post_delete_when_not_authorised(auth_client_two, post):
    url = reverse("post_delete", args=[post.id])

    response = auth_client_two.post(url)

    assert response.status_code == 404