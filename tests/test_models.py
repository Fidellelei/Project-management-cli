from models.user import User


def test_add_project():
    user = User("Alex", "alex@gmail.com")
    user.add_project("CLI Tool", "Build tool", "2026-06-30")

    assert len(user.projects) == 1
    assert user.projects[0].title == "CLI Tool"