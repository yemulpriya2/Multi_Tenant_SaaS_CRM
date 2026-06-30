Multi-Tenant SaaS CRM Backend

Overview

A production-ready Customer Relationship Management (CRM) backend built with Django. The application supports multiple companies (tenants) on a single platform while ensuring complete data isolation between organizations.

Features

- Multi-Tenant Architecture
- Custom User Model
- Company Management
- Customer Management
- Lead Tracking
- Task Management
- Role-Based Access Control (RBAC)
- Company Isolation
- Soft Delete
- Audit Logging
- Dashboard Analytics
- Custom Managers
- Service Layer Architecture
- Tenant Middleware


Tech Stack

- Python
- Django
- SQLite (Development)


Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies using "pip install -r requirements.txt".
4. Run "python manage.py makemigrations".
5. Run "python manage.py migrate".
6. Create a superuser using "python manage.py createsuperuser".
7. Start the server using "python manage.py runserver".

Project Structure

- "accounts/" – Authentication and user management
- "companies/" – Tenant management
- "crm/" – Customers, leads, tasks, audit logs
- "services/" – Business logic
- "logs/" – Application logs


