import csv

from model import Vacancy
import logging


logger = logging.getLogger(__name__)


def save_to_csv(vacancies: list[Vacancy], filename: str='vacancies.csv'):
    """
    Сохранение рузультатов в файл csv.
    args:
        vacancies: Список вакансий.
        filename: Название файла для записи данных, по умолчанию 'vacancies.csv'.
    return: 
        Ничего не возвращает.
    """
    
    if not vacancies:
         logger.warning('Нет вакансий для записи!')
         return
    list_vacancies_dicts = [vacancy.to_dict() for vacancy in vacancies]
     
    with open(filename, mode='w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(f=file, fieldnames=vacancies[0].to_dict().keys())
        writer.writeheader()
        writer.writerows(list_vacancies_dicts)
        logger.info(f'Рузультаты сохранены в файл - {filename}')