from src.aeroplane import Aeroplane
from src.api import AeroplanesAPI
from src.storage import JSON


def user_interaction():
    """Запускает консольный интерфейс для поиска, фильтрации, сортировки и сохранения данных о самолётах."""
    api = AeroplanesAPI()
    country = input("Название странны - ")
    data_list = api.get_aeroplanes(country)
    aeroplanes_list = Aeroplane.cast_to_object_list(data_list)
    user_aneswer = None

    while user_aneswer != 0:
        print(
            "1 - Сохранить самолёты в JSON-файл\n"
            "2 - Показать топ N самолётов по скорости полёта\n"
            "3 - Показать топ N самолётов по высоте полёта\n"
            "4 - Получить самолеты по стране их регестрации\n"
            "5 - Показать json файл\n"
            "6 - Удалить самолет из json файла\n"
            "0 -Выход\n"
        )
        user_aneswer = int(input())

        if user_aneswer == 1:
            file_name = input("Название файла - ")
            saver = JSON()
            print(saver.add_aeroplane_to_json(aeroplanes_list, file_name))

        elif user_aneswer == 2:
            quantity_top = int(input("Сколько самолетов вывести - "))
            print(f"Топ {quantity_top} самолетов по скорости полета")
            top_aeroplanses_speed = sorted(aeroplanes_list, reverse=True)
            for i in range(len(top_aeroplanses_speed[:quantity_top])):
                print(f"{i+1}. {top_aeroplanses_speed[i]}")
            print()

        elif user_aneswer == 3:
            quantity_top = int(input("Сколько самолетов вывести - "))
            print(f"Топ {quantity_top} самолетов по высоте полета")
            top_aeroplanses_height = sorted(
                aeroplanes_list, key=lambda x: x.baro_altitude, reverse=True
            )
            for i in range(len(top_aeroplanses_height[:quantity_top])):
                print(f"{i+1}. {top_aeroplanses_height[i]}")

        elif user_aneswer == 4:
            country_regestration = input("Какой страны регестрации вывести самолеты - ")
            sort_to_country_regist = Aeroplane.sorted_to_country(
                aeroplanes_list, country_regestration
            )
            for i in range(len(sort_to_country_regist)):
                print(f"{i+1}. {sort_to_country_regist[i]}")
            print()

        elif user_aneswer == 5:
            file_name = input("Введите название файла - ")
            saver = JSON()
            print(saver.show_all_json(file_name))

        elif user_aneswer == 6:
            file_name = input("Введите название файла - ")
            aeroplane_callsing = input("Введите название самолета для удаления - ")
            saver = JSON()
            print(saver.delete_aeroplane_json(aeroplane_callsing, file_name))


user_interaction()
