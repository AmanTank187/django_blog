import pytest
from blog.models import Post


@pytest.mark.django_db
def test_create_post():
    post = Post.objects.create(
        title="Hello",
        content="Test body"
    )

    assert post.title == "Hello"