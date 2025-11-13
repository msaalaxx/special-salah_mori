import re


def is_valid_email(email: str) -> bool:
    if not email or not isinstance(email, str):
        return False

    pattern = r'^[a-zA-Z0-9][a-zA-Z0-9._%+-]{0,63}@[a-zA-Z0-9][a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if len(email) > 254:
        return False

    if '@' not in email or email.count('@') != 1:
        return False

    local_part, domain = email.split('@', 1)

    if len(local_part) > 64:
        return False

    return re.match(pattern, email) is not None


def validate_email_with_feedback(email: str) -> tuple[bool, str]:
    if not email or not isinstance(email, str):
        return False, "Email не может быть пустым"

    email = email.strip()

    if len(email) > 254:
        return False, "Email слишком длинный (максимум 254 символа)"

    if '@' not in email:
        return False, "Email должен содержать символ @"

    if email.count('@') > 1:
        return False, "Email должен содержать только один символ @"

    local_part, domain = email.split('@', 1)

    if len(local_part) > 64:
        return False, "Локальная часть email слишком длинная (максимум 64 символа)"

    if len(local_part) == 0:
        return False, "Локальная часть email не может быть пустой"

    if len(domain) == 0:
        return False, "Домен email не может быть пустым"

    if '.' not in domain:
        return False, "Домен должен содержать точку"

    pattern = r'^[a-zA-Z0-9][a-zA-Z0-9._%+-]{0,63}@[a-zA-Z0-9][a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if not re.match(pattern, email):
        return False, "Некорректный формат email. Пример: example@mail.ru"

    return True, "Email корректен"