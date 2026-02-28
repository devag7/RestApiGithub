from dataclasses import dataclass, asdict


@dataclass
class Salary:
    id: str
    salary_id: int
    employee_id: int
    basic_salary: float
    bonus: float
    allowances: float

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)