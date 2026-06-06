import allure
import data


class TestUserSignUp:

    @allure.title('Успешная регистрация нового пользователя с уникальным email')
    def test_user_signup(self, data_for_signup):
        user_api, email, password = data_for_signup
        response = user_api.signup_user(email, password)

        assert response.status_code == 201 and all(key in response.json()
                                                   for key in data.signup_keys_in_response)

    @allure.title('Повторная регистрация пользователя')
    def test_user_signup_repeated(self, data_for_signup):
        user_api, email, password = data_for_signup
        user_api.signup_user(email, password)
        response = user_api.signup_user(email, password)

        assert response.status_code == 400 and response.json(
        )['message'] == data.user_signup_repeat_response[400]
