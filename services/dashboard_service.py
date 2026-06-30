from crm.models import Customer
from crm.models import Lead
from crm.models import Task

class DashboardService:
    @staticmethod
    def company_statistics(company):
        return {
            'customers':
            Customer.objects.filter(
                company=company,
                is_deleted=False,
            ).count(),

            'leads':
            Lead.objects.filter(
                company=company,
            ).count(),

            'completed_tasks':
            Task.objects.filter(
                assigned_to__company=company,
                completed=True,
            ).count(),

            'pending_tasks':
            Task.objects.filter(
                assigned_to__company=company,
                completed=False,
            ).count(),
        }