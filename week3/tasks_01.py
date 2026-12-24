def is_adult(age):
    return age >= 18

print(is_adult(17))
print(is_adult(18))
print(is_adult(25))

def format_user(name, role="QA"):
    return f"{name} ({role})"

print(format_user("Anna"))
print(format_user("Garegin", "Dev"))

def clean_email(raw):
    return raw.strip().lower()

print(clean_email("  QA.Test@Example.COM "))

def is_valid_email(email):
    if email.count("@") != 1 or email.startswith("@"):
        return False
    return True

print(is_valid_email("qa@test.ru"))
print(is_valid_email("@test.ru"))
print(is_valid_email("a@@b.ru"))
print(is_valid_email("qa.test.ru"))
