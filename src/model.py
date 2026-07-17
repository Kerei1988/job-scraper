from dataclasses import dataclass, asdict


@dataclass
class Vacancy:
    """
    Модель данных для вакансии.
    Attributes:
        title: Название вакансии 
        company: Компания 
        city: Город
        salary: Зарабатная плата.
        experience: Требуемый опыт работы.
        work_format: Формат работы (удалёнка,офис)
        url: Ссылка на вакансию.
    """

    title: str 
    company: str | None = None
    city: str | None = None
    salary: str | None = None
    experience: str | None = None
    work_format: str | None = None
    url: str | None = None

    def to_dict(self) -> dict:
        """"
        Возвращает вакансию в виде словаря для сохранения в CSV/JSON.
        """
        return asdict(self)