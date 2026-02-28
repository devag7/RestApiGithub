from dataclasses import dataclass, asdict


@dataclass
class Department:
    id: str
    department_id: int
    department_name: str
    location: str

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)
        