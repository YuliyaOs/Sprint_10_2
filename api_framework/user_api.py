from api_framework.base_api import BaseApi
import configuration
import allure


class UserApi(BaseApi):

    @allure.step('Регистрируем пользователя')
    def signup_user(self, email, password):
        payload = {"email": email,
                   "password": password,
                   "submitPassword": password}
        response = self.post_request(
            configuration.SIGNUP, data=payload)
        return response

    @allure.step('Создаем пользователя со статусом админа')
    def signup_admin(self, email, password):
        payload = {"email": email,
                   "password": password,
                   "submitPassword": password, 'admin': True}
        response = self.post_request(
            configuration.SIGNUP, data=payload)
        return response

    @allure.step('Авторизуем пользователя')
    def signin_user(self, email, password):
        payload = {"email": email,
                   "password": password}
        response = self.post_request(
            configuration.SIGNIN, data=payload)
        return response

    @allure.step('Удаляем пользователя')
    def delete_user(self, token, user_id):
        headers = {'Authorization': 'Bearer ' + token}
        response = self.delete_request(
            configuration.DELETE_USER, headers=headers)
        return response
