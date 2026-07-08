BASE_URL = "https://hh.ru" # базовый URL

SEARCH_URL = f"{BASE_URL}/vacancies/python-razrabotchik" # URL поиска

RESULTS_CONTAINER = '[data-qa="vacancy-serp__results"]' # контейнер с результатами

VACANCY_CARD = '[data-qa="vacancy-serp__vacancy"]' # отдельная карточка

TITLE = '[data-qa="serp-item__title-text"]' # название

COMPANY = '[data-qa="vacancy-serp__vacancy-employer-text"]' # компания

ADDRESS = '[data-qa="vacancy-serp__vacancy-address"]' # город

WORK_EXPERIENCE = '[data-qa*="work-experience"]' # опыт (содержит подстроку)

WORK_SCHEDULE = '[data-qa="vacancy-label-work-schedule-remote"]' # формат удалёнки

SALARY_SELECTOR = 'span[class*="magritte-text_typography-label-1-regular"]'  # З/П

LINK_VACANCY = 'a[data-qa="serp-item__title"]'

SHEET_CONTAINER = '[data-qa="bottom-sheet-container"]'

SEARCH_INPUT = '[data-qa="search-input"]'

CLOSE_SHEET_CONTAINER = '[data-qa="signup-modal-close"]'

PAGER_BLOCK = '[data-qa="pager-block"]'

PAGER_PAGE = '[data-qa="pager-page"]'