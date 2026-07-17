"""Конфигурация и селекторы для парсинга hh.ru."""

from pathlib import Path

# --- URL ---
BASE_URL = "https://hh.ru"

# --- Селекторы: поиск ---
SEARCH_INPUT = '[data-qa="search-input"]'
SHEET_CONTAINER = '[data-qa="bottom-sheet-container"]'
CLOSE_SIGNUP_MODAL = '[data-qa="signup-modal-close"]'

# --- Селекторы: результаты ---
RESULTS_CONTAINER = '[data-qa="vacancy-serp__results"]'
VACANCY_CARD = '[data-qa="vacancy-serp__vacancy"]'

# --- Селекторы: карточка вакансии ---
TITLE = '[data-qa="serp-item__title-text"]'
COMPANY = '[data-qa="vacancy-serp__vacancy-employer-text"]'
ADDRESS = '[data-qa="vacancy-serp__vacancy-address"]'
WORK_EXPERIENCE = '[data-qa*="work-experience"]'
WORK_SCHEDULE = '[data-qa="vacancy-label-work-schedule-remote"]'
SALARY_SELECTOR = 'span[class*="magritte-text_typography-label-1-regular"]'
LINK_VACANCY = 'a[data-qa="serp-item__title"]'

# --- Селекторы: пагинация ---
PAGER_BLOCK = '[data-qa="pager-block"]'
PAGER_PAGE = '[data-qa="pager-page"]'

# --- Выходные данные ---
DATA_DIR = Path('data')
DATA_DIR.mkdir(exist_ok=True)