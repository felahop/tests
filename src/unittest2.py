documents = [
        {"type": "passport", "number": "2207 876234", "name": "Василий Гупкин"},
        {"type": "invoice", "number": "11-2", "name": "Геннадий Покемонов"},
        {"type": "insurance", "number": "10006", "name": "Аристарх Павлов"},
        {"type": "driver license", "number": "5455 028765", "name": "Василий Иванов"},
      ]

directories = {
        '1': ['2207 876234', '11-2', '5455 028765'],
        '2': ['10006'],
        '3': []
      }

def get_name(doc_number):
    # your code
    for dict in documents:
        if dict['number'] == doc_number:
            return dict['name']
    else:
        return "Документ не найден"

def get_directory(doc_number):
    # your code
    if doc_number in directories.get('1'):
        return "1"
    elif doc_number in directories.get('2'):
        return "2"
    elif doc_number in directories.get('3'):
        return "3"
    else:
        return "Полки с таким документом не найдено"

def add(document_type, number, name, shelf_number):
    # your code
    documents.append({"type": document_type, "number": number, "name": name,})
    directories[str(shelf_number)].append(number)