
import pytest
from api_framework.user_api import UserApi
from api_framework.adv_api import AdvApi
import pytest
from helpers import generate_data
import data


def data_for_create_user():
    email = generate_data.generate_email()
    password = generate_data.generate_random_string(10)
    return email, password


@pytest.fixture
def data_for_signup():
    email, password = data_for_create_user()
    user_api = UserApi()
    return user_api, email, password


@pytest.fixture
def data_for_signin(admin):
    email, password = data_for_create_user()
    user_api = UserApi()
    response = user_api.signup_user(email, password)
    user_id = response.json()['user']['id']
    yield email, password
    user_api.delete_user(admin, user_id)


@pytest.fixture
def admin():
    email, password = data_for_create_user()
    user_api = UserApi()
    response = user_api.signup_admin(email, password)
    token = (response.json()['access_token'])['access_token']
    return token


@pytest.fixture
def user(admin):
    email, password = data_for_create_user()
    user_api = UserApi()
    response = user_api.signup_user(email, password)
    user_id = response.json()['user']['id']
    token = (response.json()['access_token'])['access_token']
    yield token
    user_api.delete_user(admin, user_id)


@pytest.fixture
def user_2(admin):
    email, password = data_for_create_user()
    user_api = UserApi()
    response = user_api.signup_user(email, password)
    user_id = response.json()['user']['id']
    token = (response.json()['access_token'])['access_token']
    yield token
    user_api.delete_user(admin, user_id)


@pytest.fixture
def data_for_create_adv():
    name = data.create_adv_data['name']
    price = data.create_adv_data['price']
    category = data.create_adv_data['category']
    condition = data.create_adv_data['condition']
    city = data.create_adv_data['city']
    description = data.create_adv_data['description']
    images = data.create_adv_data['images']
    return name, price, category, condition, city, description, images


@pytest.fixture
def adv(data_for_create_adv, user):
    response = AdvApi().create_adv(user, data_for_create_adv)
    adv_id = response.json()['id']
    yield adv_id
    AdvApi().delete_adv(adv_id, user)


@pytest.fixture
def data_for_edit_adv():
    name = data.edit_adv_data['name']
    price = data.edit_adv_data['price']
    category = data.edit_adv_data['category']
    condition = data.edit_adv_data['condition']
    city = data.edit_adv_data['city']
    description = data.edit_adv_data['description']
    images = data.edit_adv_data['images']
    return name, price, category, condition, city, description, images


@pytest.fixture
def data_for_delete_adv(user, data_for_create_adv):
    response = AdvApi().create_adv(user, data_for_create_adv)
    adv_id = response.json()['id']
    return adv_id
