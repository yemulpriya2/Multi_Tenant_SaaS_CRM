from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Customer
from .models import Lead
from .models import Task
from services.dashboard_service import DashboardService

# Create your views here.

@login_required
def dashboard(request):
    statistics=DashboardService.company_statistics(
        request.company
    )

    return render(request,'dashboard.html',statistics)
