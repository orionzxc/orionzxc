import json

def json_to_dict_list(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return json.load(file)
    except Exception as e:
        print(f"Ошибка загрузки файла: {e}")
        return []

def dict_list_to_json(dict_list, filename):
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(dict_list, file, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Ошибка сохранения файла: {e}")
        return False