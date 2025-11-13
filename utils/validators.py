def validate_name(name: str) -> tuple[bool, str]:
    if len(name.strip()) < 2:
        return False, "Имя должно содержать минимум 2 символа"
    return True, ""

def validate_date(date: str) -> tuple[bool, str]:
    if len(date.strip()) < 5:
        return False, "Некорректный формат даты"
    return True, ""