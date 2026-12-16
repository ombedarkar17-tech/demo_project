from django.test import TestCase
from .models import Employee


class EmployeeModelTest(TestCase):

    def setUp(self):
        self.employee = Employee.objects.create(
            name="om",
            email="om.bedarkar25-26dse@aiml.sce.edu.in",
            department="aiml",
            salary=20000
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name, "om")

    def test_employee_email(self):
        self.assertEqual(self.employee.email, "om.bedarkar25-26dse@aiml.sce.edu.in")

    def test_employee_department(self):
        self.assertEqual(self.employee.department, "aiml")

    def test_employee_salary(self):
        self.assertEqual(self.employee.salary, 20000)