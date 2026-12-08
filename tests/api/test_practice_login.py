import allure
import pytest

from tests.support.asserts import assert_status

pytestmark = [allure.epic("BookShelf API"), allure.feature("Вход по паролю")]


@allure.title("Вход: пароль из 12 символов - статус ok")
@pytest.mark.req("BS-12")
def test_long_password_login_ok(api):
    response = api.login(username="autotest_user", password="a" * 12)

    assert_status(response, 200)
    assert response.json()["status"] == "ok"


@allure.title("Вход: пароль из 8 символов - статус ok")
@pytest.mark.req("BS-12")
def test_min_length_password_login_ok(api):
    response = api.login(username="autotest_user", password="a" * 8)

    assert_status(response, 200)
    assert response.json()["status"] == "ok"


@allure.title("Вход: пароль из 7 символов - ошибка 422")
@pytest.mark.req("BS-12")
def test_below_min_length_password_rejected(api):
    response = api.login(username="autotest_user", password="a" * 7)

    assert_status(response, 422)


@allure.title("Вход: пустой пароль - ошибка 422")
@pytest.mark.req("BS-12")
def test_empty_password_rejected(api):
    response = api.login(username="autotest_user", password="")

    assert_status(response, 422)
