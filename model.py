from dataclasses import dataclass, asdict


@dataclass
class Vacancy:

    title: str 
    company: str | None = None
    city: str | None = None
    salary: str | None = None
    experience: str | None = None
    work_format: str | None = None
    url: str | None = None

    def to_dict(self) -> dict:
        return asdict(self)