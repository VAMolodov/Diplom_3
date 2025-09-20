import requests   
from faker import Faker
from data import Urls


class UserCreate:
    def generate_user_data(): #  генерирует данные пользователя через Faker
        fake = Faker()
        return {'email': fake.email(),'password': fake.password(),'name': fake.name()}
        
    def register_new_user(user_payload): # создает уникального пользователя
        
        response = requests.post(Urls.url_create_user, data=user_payload)
        success = response.json().get('success')
        access_token = response.json().get('accessToken')
        
        return {'success': success,'accessToken': access_token,'email': user_payload['email'],'password': user_payload['password']}
    
    def del_new_user (access_token): # удаляет пользователя по токену
        headers = {'Authorization': access_token}
        response = requests.delete(Urls.url_delete_user, headers=headers)
        return response
    
    
