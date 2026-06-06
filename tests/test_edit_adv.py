import allure
from api_framework.adv_api import AdvApi
import data


class TestEditAdv:

    @allure.title('Успешное редактирование объявления')
    def test_edit_adv(self, user, adv, data_for_edit_adv):
        response = AdvApi().edit_adv(user, data_for_edit_adv, adv)
        for field in data.fields:
            assert str(response.json()[field]) == str(
                data.edit_adv_data[field])
        assert response.status_code == 200 and response.json()['updatedAt'] > response.json(
        )['createdAt']

    @allure.title('Редактирование объявления, созданного не тем пользователем, '
                  'под токеном которого производится редактирование')
    def test_edit_adv_another_user(self, adv, data_for_edit_adv, user_2):
        response = AdvApi().edit_adv(user_2, data_for_edit_adv, adv)

        assert response.status_code == 401 and response.json(
        )['message'] == data.edit_adv_another_user[401]
