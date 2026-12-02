def is_valid_email(email):
    """Проверяет, что email похож на настоящий:
    есть @, есть точка после @, нет пробелов."""
    if not isinstance(email, str):
        raise TypeError("Email должен быть строкой")

    if " " in email:
        return False

    if email.count("@") != 1:
        return False

    local, domain = email.split("@")

    if not local or not domain:
        return False

    if "." not in domain:
        return False

    return True