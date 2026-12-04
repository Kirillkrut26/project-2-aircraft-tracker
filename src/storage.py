from abc import ABC, abstractmethod
import json

import aeroplane


class Json_saver(ABC):
    @abstractmethod
    def add_aeroplane_to_json(self, aeroplane_calling):
        pass

    @abstractmethod
    def list_aeroplanes(self, list_aeroplanes_bad):
        pass

    @abstractmethod
    def show_all_json(self):
        pass

    @abstractmethod
    def delete_aeroplane_json(self, aeroplane_callsing):
        pass



class JSON(Json_saver):
    def add_aeroplane_to_json(self, list_aeroplanes_bad):
        data = self.list_aeroplanes(list_aeroplanes_bad)
        with open('aeroplanes.json', 'w') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def list_aeroplanes(self, list_aeroplanes_bad):
        result = []
        for item in list_aeroplanes_bad:
            result.append(aeroplane.Aeroplane.to_dict(item))

        return result

    def show_all_json(self):
        with open('aeroplanes.json') as file:
            data = json.load(file)
        return data

    def delete_aeroplane_json(self, aeroplane_callsing):
        with open('aeroplanes.json') as file:
            data = json.load(file)
            new_data = [x for x in data if x.get('callsign') != aeroplane_callsing]

        with open('aeroplanes.json', 'w') as file:
            json.dump(new_data, file, ensure_ascii=False, indent=4)