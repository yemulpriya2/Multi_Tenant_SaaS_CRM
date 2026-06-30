from crm.models import Lead

class LeadService:

    @staticmethod
    def assign_lead(company,customer,employee):
        return Lead.objects.create(
            company=company,
            customer=customer,
            assigned_to=employee,
        )