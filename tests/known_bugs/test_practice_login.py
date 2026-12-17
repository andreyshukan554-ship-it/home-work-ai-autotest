"""Тесты на учебные баги тренажера. Красные, пока баг не исправлен: это найденный баг.

В обычный прогон не входят (маркер known_bug), запуск - make test-bugs.
Ожидание - из specs/requirements.md (BS-12: пароль короче 8 символов - 422),
сервис отвечает 200 (ADR-0002: тест остается красным).
"""
import allure
import pytest

from tests.support.asserts import assert_status

pytestmark = [allure.epic("BookShelf API"), allure.feature("Учебные баги")]


@allure.title("Вход: пароль из 7 символов - ошибка 422")
@allure.issue("https://qahacking.up.railway.app/docs#/", "Учебный баг BS-12: короткий пароль принят")
@pytest.mark.known_bug
@pytest.mark.req("BS-12")
def test_below_min_length_password_rejected(api):
    response = api.login(username="autotest_user", password="a" * 7)

    assert_status(response, 422)


@allure.title("Вход: пустой пароль - ошибка 422")
@allure.issue("https://qahacking.up.railway.app/docs#/", "Учебный баг BS-12: пустой пароль принят")
@pytest.mark.known_bug
@pytest.mark.req("BS-12")
def test_empty_password_rejected(api):
    response = api.login(username="autotest_user", password="")

    assert_status(response, 422)
