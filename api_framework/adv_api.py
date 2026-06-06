from api_framework.base_api import BaseApi
import configuration
import allure
from requests_toolbelt import MultipartEncoder


class AdvApi(BaseApi):

    @allure.step('Создаем объявление')
    def create_adv(self, token, data_for_create_adv):
        name, price, category, condition, city, description, images = data_for_create_adv

        payload = MultipartEncoder(
            fields={'name': name, 'price': price, 'category': category, 'condition': condition,
                    'city': city, 'description': description, 'images': images
                    })
        headers = {'Authorization': 'Bearer ' + token,
                   'Content-Type': payload.content_type}
        response = self.post_request(
            configuration.CREATE_ADV, data=payload, headers=headers)
        return response

    @allure.step('Редактируем объявление')
    def edit_adv(self, token, data_for_create_adv, adv_id):
        name, price, category, condition, city, description, images = data_for_create_adv

        payload = MultipartEncoder(
            fields={'name': name, 'price': price, 'category': category, 'condition': condition,
                    'city': city, 'description': description, 'images': images
                    })
        headers = {'Authorization': 'Bearer ' + token,
                   'Content-Type': payload.content_type}
        response = self.patch_request(
            configuration.EDIT_ADV+str(adv_id), data=payload, headers=headers)
        return response

    @allure.step('Удаляем объявление')
    def delete_adv(self, adv_id, token):
        headers = {'Authorization': 'Bearer ' + token}
        response = self.delete_request(
            configuration.DELETE_ADV+str(adv_id), headers=headers)
        return response
