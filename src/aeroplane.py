class Aeroplane:
    def __init__(self, callsign: str, origin_country: str, velocity:int | float, baro_altitude:float):
        if not callsign:
            self.__callsign = 'Неизвестен'
        else:
            self.__callsign = callsign  #название
        if not origin_country:
            self.__origin_country = 'Неизвестна'
        else:
            self.__origin_country = origin_country #страна
        if velocity is None or velocity < 0:
            self.__velocity = 0
        else:
            self.__velocity = velocity #скорость
        if baro_altitude is None or baro_altitude < 0:
            self.__baro_altitude = 0
        else:
            self.__baro_altitude = baro_altitude   # скорость



