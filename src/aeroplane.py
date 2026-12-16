from black.linegen import remove_with_parens


class Aeroplane:
    """Класс для представления самолёта с валидацией атрибутов и методами сравнения по скорости и высоте."""
    def __init__(
        self,
        callsign: str,
        origin_country: str,
        velocity: int | float,
        baro_altitude: float,
    ):
        self.__callsign = callsign.strip() if callsign else "Неизвестен"  # название
        self.__origin_country = (
            origin_country.strip() if origin_country else "Неизвестна"
        )  # страна
        self.__velocity = (
            velocity if velocity is not None and velocity > 0 else 0
        )  # скорость
        self.__baro_altitude = (
            baro_altitude if baro_altitude is not None and baro_altitude > 0 else 0
        )

    @property
    def callsign(self) -> str:
        return self.__callsign

    @property
    def origin_country(self) -> str:
        return self.__origin_country

    @property
    def velocity(self) -> int | float:
        return self.__velocity

    @property
    def baro_altitude(self) -> int | float:
        return self.__baro_altitude

    def __str__(self):
        return f"Самолет {self.callsign}, страна {self.origin_country}, скорость {self.velocity} км/ч, {self.baro_altitude} м."

    def __lt__(self, other):
        return self.velocity < other.velocity

    def __gt__(self, other):
        return self.velocity > other.velocity

    def __eq__(self, other):
        return self.velocity == other.velocity

    def is_higher_than(self, other):
        return self.baro_altitude > other.baro_altitude

    @classmethod
    def cast_to_object_list(cls, list_aeroplanes: list):
        """Преобразует сырой список списков с данными от API в список экземпляров класса Aeroplane."""
        result = []
        for i in list_aeroplanes:
            callsing = i[1]
            origin_country = i[2]
            velocity = i[9]
            baro_altitude = i[7]
            result.append(cls(callsing, origin_country, velocity, baro_altitude))
        return result

    def to_dict(self):
        """Преобразует атрибуты экземпляра самолёта в словарь для сохранения в JSON."""
        return {
            "callsign": self.callsign,
            "origin_country": self.origin_country,
            "velocity": self.velocity,
            "baro_altitude": self.baro_altitude,
        }

    @classmethod
    def sorted_to_country(cls, list_aeroplanes: list, country_regestration: str):
        """Фильтрует список самолётов по указанной стране регистрации."""
        return [
            x for x in list_aeroplanes if x.__origin_country == country_regestration
        ]
