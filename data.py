
signup_keys_in_response = ['user', 'access_token']
signin_keys_in_response = ['user', 'token']
fields = ['name', 'price', 'category',
                  'condition', 'city', 'description']
user_signup_repeat_response = {400: "Почта уже используется"}
edit_adv_another_user = {401:
                         "Оффер не найден или у вас "
                         "нет прав на его редактирование"}
delete_adv = {200: 'Объявление удалено успешно'}

create_adv_data = {
    'name': 'Букет пионов',
    'price': '4000',
    'category': 'Цветы',
    'condition': 'Новый',
    'city': 'Москва',
    'description': 'Букет свежих пионов',
    'images': (
        '/Users/oslavskaya/Sprint_10_2/images/img_pion.jpeg',
        open('images/img_pion.jpeg', 'rb'),
        'text/plain'
    )
}

edit_adv_data = {
    'name': 'Фикус',
    'price': '6000',
    'category': 'Хобби',
    'condition': 'Б/У',
    'city': 'Тверь',
    'description': 'Фикус зеленый',
    'images': (
        '/Users/oslavskaya/Sprint_10_2/images/img_ficus.jpeg',
        open('images/img_ficus.jpeg', 'rb'),
        'text/plain'
    )
}
