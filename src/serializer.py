import csv
import logging

from model import Vacancy
from config import DATA_DIR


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
    
    filepath = DATA_DIR/filename

    if not vacancies:
         logger.warning('Нет вакансий для записи!')
         return
    list_vacancies_dicts = [vacancy.to_dict() for vacancy in vacancies]
     
    with open(file=filepath, mode='w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(f=file, fieldnames=vacancies[0].to_dict().keys())
        writer.writeheader()
        writer.writerows(list_vacancies_dicts)
        logger.info(f'Результаты сохранены в файл - {filename}')