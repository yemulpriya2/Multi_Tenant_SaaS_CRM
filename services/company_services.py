from companies.models import Company

class CompanyService:

    @staticmethod
    def create_company(name,email,phone,address):
        return Company.objects.create(
            name=name,
            email=email,
            phone=phone,
            address=address,
        )