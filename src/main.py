import aeroplane
from src.aeroplane import Aeroplane
from src.api import AeroplanesAPI
from src.storage import JSON

country = input('Название странны - ')
data_list = AeroplanesAPI.get_aeroplanes(country)
aeroplanes_list = JSON.list_aeroplanes(data_list)
print(aeroplanes_list)



