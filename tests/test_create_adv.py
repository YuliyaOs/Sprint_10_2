import allure
from api_framework.adv_api import AdvApi


class TestCreateAdv:

    @allure.title('Успешное создание объявления')
    def test_create_adv(self, user, data_for_create_adv):
        response = AdvApi().create_adv(user, data_for_create_adv)

        assert response.status_code == 201 and len(
            response.json()) > 10 and 'createdAt' in response.json()
