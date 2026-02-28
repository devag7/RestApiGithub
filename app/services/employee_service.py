import uuid
from typing import List, Optional
from app.models.employee import Employee
from app.repositories.json_repository import JsonRepository


class EmployeeService:

    def __init__(self):
        self.repo = JsonRepository(
    filepath="data/employees.json",
    model_cls=Employee
)

    def get_all(self) -> List[Employee]:
        return self.repo.get_all()

    def get_by_id(self, emp_id: str) -> Optional[Employee]:
        return self.repo.get_by_id(emp_id)

    def create(self, data: dict) -> Employee:
        employee = Employee(
            id=str(uuid.uuid4()),
            employee_id=data["employee_id"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            gender=data["gender"],
            date_of_birth=data["date_of_birth"],
            department_id=data.get("department_id")
        )
        return self.repo.create(employee)

    def update(self, emp_id: str, data: dict):
        existing = self.repo.get_by_id(emp_id)
        if not existing:
            return None

        for key, value in data.items():
            if hasattr(existing, key):
                setattr(existing, key, value)

        return self.repo.update(emp_id, existing)

    def delete(self, emp_id: str) -> bool:
        return self.repo.delete(emp_id)