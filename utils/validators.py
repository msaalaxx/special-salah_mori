from datetime import datetime


def validate_name(name: str) -> tuple[bool, str]:
    if len(name.strip()) < 2:
        return False, "Имя должно содержать минимум 2 символа"
    return True, ""


def validate_date(date: str) -> tuple[bool, str]:
    if len(date.strip()) < 5:
        return False, "Некорректный формат даты"

    try:
        # Пробуем преобразовать в дату
        input_date = datetime.strptime(date, '%d.%m.%Y').date()
        today = datetime.now().date()

        # Проверяем что дата не в прошлом
        if input_date < today:
            return False, "Дата мероприятия не может быть в прошлом"

        return True, ""
    except ValueError:
        return False, "Некорректный формат даты. Используйте ДД.ММ.ГГГГ"
