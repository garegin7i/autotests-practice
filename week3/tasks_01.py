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
