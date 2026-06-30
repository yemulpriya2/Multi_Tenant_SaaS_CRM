def is_company_admin(user):
    return user.is_company_admin


def is_employee(user):
    return not user.is_company_admin

