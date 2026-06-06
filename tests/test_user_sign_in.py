import allure
import data
from api_framework.user_api import UserApi


class TestUserSignIn:

    @allure.title('Успешная авторизация ранее зарегистрированного пользователя')
    def test_user_signin(self, data_for_signin):
        email, password = data_for_signin
        response = UserApi().signin_user(email, password)

        assert response.status_code == 201 and all(key in response.json()
                                                   for key in data.signin_keys_in_response)
