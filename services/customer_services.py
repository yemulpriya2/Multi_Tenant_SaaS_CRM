from crm.models import Customer

class CustomerService:

    @staticmethod
    def create_customer(company,name,email,phone,city):
        return Customer.objects.create(
            company=company,
            name=name,
            email=email,
            phone=phone,
            city=city,
        )