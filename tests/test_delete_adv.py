import allure
from api_framework.adv_api import AdvApi
import data


class TestDeleteAdv:

    @allure.title('Успешное удаление объявления')
    def test_delete_adv(self, data_for_delete_adv, user):
        response = AdvApi().delete_adv(data_for_delete_adv, user)

        assert response.status_code == 200 and response.json()[
            'message'] == data.delete_adv[200]
