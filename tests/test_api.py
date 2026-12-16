
from unittest.mock import Mock, patch

from src.api import AeroplanesAPI


def test_get_airplanes():
    api = AeroplanesAPI()

    response1 = Mock()
    response1.status_code = 200
    response1.json.return_value = [
        {"boundingbox": ["1", "2", "3", "4"]}
    ]

    response2 = Mock()
    response2.json.return_value = {"states": [["plane1"]]}

    with patch("src.api.get", side_effect=[response1, response2]):
        result = api.get_aeroplanes("Russia")

    assert result == [["plane1"]]


def test_get_airplanes_error():
    api = AeroplanesAPI()

    response = Mock()
    response.status_code = 404

    with patch("src.api.get", return_value=response):
        result = api.get_aeroplanes("Russia")

    assert result == []


def test_get_airplanes_connection_error():
    api = AeroplanesAPI()

    with patch("src.api.get", side_effect=ConnectionError):
        result = api.get_aeroplanes("Russia")

    assert result == []


def test_get_airplanes_index_error():
    api = AeroplanesAPI()

    response = Mock()
    response.status_code = 200
    response.json.return_value = []

    with patch("src.api.get", return_value=response):
        result = api.get_aeroplanes("Russia")

    assert result == []


def test_openstreetmap_url():
    api = AeroplanesAPI()

    assert api.openstreetmap_url == "https://nominatim.openstreetmap.org/search"


def test_opensky_url():
    api = AeroplanesAPI()

    assert api.opensky_url == "https://opensky-network.org/api/states/all?"
