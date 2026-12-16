import pytest


@pytest.mark.parametrize( 'username, password',
                          [("user", "user"), ("admin", "admin")]
)
def test_login_admin(login_page, dashboard_page, username, password):
    login_page.navigate()
    login_page.login(username, password)
    dashboard_page.check_login_message(username)



