from dataclasses import dataclass, asdict
from typing import Optional


@dataclass
class Employee:
    id: str
    employee_id: int
    first_name: str
    last_name: str
    gender: str
    date_of_birth: str
    department_id: Optional[int] = None

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)