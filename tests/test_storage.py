from unittest.mock import Mock, patch

from src.storage import JSON



def test_add_aeroplane_to_json():
    storage = JSON()

    with patch.object(storage, "list_aeroplanes", return_value=[{"callsign": "ABC"}]):
        with patch("builtins.open"):
            with patch("src.storage.json.dump") as dump:
                result = storage.add_aeroplane_to_json([])

    assert result == "Успешно"
    dump.assert_called_once()



def test_add_aeroplane_file_not_found():
    storage = JSON()

    with patch("builtins.open", side_effect=FileNotFoundError):
        result = storage.add_aeroplane_to_json([])

    assert result == "Файл не найден"


def test_list_aeroplanes():
    storage = JSON()
    plane = Mock()

    with patch("src.storage.aeroplane.Aeroplane.to_dict", return_value={"callsign": "ABC"}):
        result = storage.list_aeroplanes([plane])

    assert result == [{"callsign": "ABC"}]


def test_show_all_json():
    storage = JSON()

    with patch("builtins.open"):
        with patch("src.storage.json.load", return_value=[{"callsign": "ABC"}]):
            result = storage.show_all_json()

    assert result == [{"callsign": "ABC"}]


def test_show_all_json_file_not_found():
    storage = JSON()

    with patch("builtins.open", side_effect=FileNotFoundError):
        result = storage.show_all_json()

    assert result == "Файл не найден"


def test_delete_aeroplane_json():
    storage = JSON()

    with patch("builtins.open"):
        with patch("src.storage.json.load", return_value=[
            {"callsign": "ABC"},
            {"callsign": "DEF"}
        ]):
            with patch("src.storage.json.dump") as dump:
                result = storage.delete_aeroplane_json("ABC")

    assert result == "Успешно"
    dump.assert_called_once()


def test_delete_aeroplane_file_not_found():
    storage = JSON()

    with patch("builtins.open", side_effect=FileNotFoundError):
        result = storage.delete_aeroplane_json("ABC")

    assert result == "Файл не найден"
