from abc import ABC, abstractmethod
import json

import aeroplane


class Json_saver(ABC):
    """Абстрактный базовый класс-коннектор для работы с хранилищем данных о самолётах."""
    @abstractmethod
    def add_aeroplane_to_json(self, list_aeroplanes_bad, file_name='data.json'):
        pass

    @abstractmethod
    def list_aeroplanes(self, list_aeroplanes_bad):
        pass

    @abstractmethod
    def show_all_json(self, file_name= 'data.json'):
        pass

    @abstractmethod
    def delete_aeroplane_json(self, aeroplane_callsing, file_name= 'data.json'):
        pass


class JSON(Json_saver):
    """Класс для сохранения, чтения и удаления информации о самолётах в JSON-файлах."""
    def add_aeroplane_to_json(self, list_aeroplanes_bad, file_name= 'data.json'):
        """Конвертирует список объектов самолётов в словари и сохраняет их в JSON-файл."""
        data = self.list_aeroplanes(list_aeroplanes_bad)
        try:
            with open(f"../data/{file_name}", "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
        except FileNotFoundError:
            return "Файл не найден"
        else:
            return "Успешно"

    def list_aeroplanes(self, list_aeroplanes_bad):
        result = []
        for item in list_aeroplanes_bad:
            result.append(aeroplane.Aeroplane.to_dict(item))

        return result

    def show_all_json(self, file_name= 'data.json'):
        """Читает и возвращает список всех сохранённых записей о самолётах из JSON-файла."""
        try:
            with open(f"../data/{file_name}", "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return "Файл не найден"
        else:
            return data

    def delete_aeroplane_json(self, aeroplane_callsing, file_name= 'data.json'):
        """Удаляет запись о самолёте из JSON-файла по его названию(callsign)."""
        try:
            with open(f"../data/{file_name}", "r", encoding="utf-8") as file:
                data = json.load(file)
                new_data = [x for x in data if x.get("callsign") != aeroplane_callsing]

            with open(f"../data/{file_name}", "w", encoding="utf-8") as file:
                json.dump(new_data, file, ensure_ascii=False, indent=4)

        except FileNotFoundError:
            return "Файл не найден"

        else:
            return "Успешно"
