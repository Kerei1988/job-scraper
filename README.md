# Название проекта
JOB-SCRAPER

## Описание
Парсинг вакансий с сайта www.hh.ru
Проходит по карточкам вакансий и извлекает:
    title: Название вакансии 
    company: Компания 
    city: Город
    salary: Заработная плата.
    experience: Требуемый опыт работы.
    work_format: Формат работы (удалёнка,офис)
    url: Ссылка на вакансию.

## Технологии
Python
Playwright
logging
csv
dataclasses
pathlib

## Установка
git clone ссылка на репозиторий   
python -m venv venv
pip install -r requirements.txt 
playwright install

## Запуск
python src/main.py

## Структура проекта
```
job-scraper/
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── model.py
│   ├── serializer.py
│   ├── parser_hh.py
│   └── main.py
├── data/
│   └── vacancies.csv
├── README.md
└── requirements.txt
```

## Пример работы
(env) ~\job-scraper> python src/main.py     
Введите требуюмую вакансию для парсинга: Python               
12:02:36 - __main__ - INFO - Запуск парсинга по вакансии - Python
12:02:45 - __main__ - INFO - Браузер запущен, начинаем парсинг.
12:02:46 - __main__ - INFO - Собрано вакансий: 20
12:02:46 - serializer - INFO - Результаты сохранены в файл - vacancies_Python.csv
12:02:46 - __main__ - INFO - Парсинг окончен, браузер закрыт.