from playwright.sync_api import sync_playwright, Locator, Page, Playwright, Browser
import logging

from model import Vacancy
import config


logger = logging.getLogger(__name__)

def _safe_text(element: Locator, selector: str) -> str|None:
    """
    Извлекает текст из элемента карточки.
    args:
        element: Элемент карточки вакансии.
        selector: CSS-селектор для поиска внутри element.
    
    return:
        str: текст извлеченный из элемента, либо None - если текста нет.
    """    

    count = element.locator(selector).count()
    if count > 0:
        sel = element.locator(selector)
        return sel.inner_text()
    else:
        return None



def _extract_vacancy(card: Locator) -> Vacancy:
    """
    Извлекает данные вакансии с сайта hh.ru.

    args:
        card: Карточка вакансии.

    return:
        Vacancy: Объект вакансии с заполнеными полями.
    """

    title = _safe_text(card, config.TITLE)
    if not title:
        return None

    link_vacancy = card.locator(config.LINK_VACANCY)
    link = link_vacancy.get_attribute('href') if link_vacancy else None
    
    company = _safe_text(card, config.COMPANY)
    adress = _safe_text(card, config.ADDRESS)
    work_experience = _safe_text(card, config.WORK_EXPERIENCE)
    work_shedule = _safe_text(card, config.WORK_SCHEDULE)

    salary_text = _safe_text(card, config.SALARY_SELECTOR)
    salary = salary_text if salary_text and '₽' in salary_text else 'З/П не указана'

    return Vacancy( title=title,
                    company=company,
                    city=adress,
                    experience=work_experience,
                    work_format=work_shedule, 
                    url=link,
                    salary=salary  
                    )        
   
    

def browser_initialization(vacancy: str) -> tuple[Playwright, Browser, Page]:
    """
    Функция принимает название вакансии в виде строки. 
    Запускает объек Playwright -> затем браузер Chromium ->
    открывает страницу Base_url (сайт hh.ru).
    Очищает строку поиска, и вводит строку вакансии.
    
    args:
        vacancy: str
    return:
        Возвращает кортеж объектов [Playwright, Browser, Page]
    """

    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False, args=[
                '--force-device-scale-factor=1.5'])
    
    page = browser.new_page()
    
    try:
        page.goto(config.BASE_URL)
    except Exception as e:
        logger.warning(f'Ошибка загрузки главной страницы - {e}')
        raise

    page.wait_for_selector(config.SEARCH_INPUT, state='visible')
    search_input = page.locator(config.SEARCH_INPUT)
    search_input.clear()
         
    search_input.fill(vacancy)
    if page.locator(config.SHEET_CONTAINER).count() > 0:
        search_input.press("Escape")
    search_input.press('Enter')

    if page.locator(config.CLOSE_SIGNUP_MODAL).count() > 0:
         page.locator(config.CLOSE_SIGNUP_MODAL).click()

    page.wait_for_selector(config.RESULTS_CONTAINER)
    
    return p,browser, page


def parse_page(page: Page) -> list[Vacancy]:
    """
    Парсит текущую страницу поиска hh.ru и извлекает список вакансий.
    args:
        page: объект страницы Playwright с загружеными результатами поиска.
    
    return:
        Список объектов Vacancy с заполненными полями.    
    """
    vacancies = []

    all_cards = page.locator(config.VACANCY_CARD).all()

    for card in all_cards:
        try:
            vacancy = _extract_vacancy(card)
            if vacancy:
                vacancies.append(vacancy)
        except:
            logger.warning('Битая карточка, пропускаю')
            continue

    return vacancies
    

def parse_all_pages(page: Page) -> list[Vacancy]:
    """"
    Парсит вакансии со всех страниц результата поиска.

    args:
        page: Первая страница из результата поиска.
    return:
        Список вакансий со всех страниц.
        """
     
    all_vacancies = []

    count_pager = page.locator(config.PAGER_BLOCK).count()

    if count_pager > 0:
        pager_block = page.locator(config.PAGER_BLOCK)
        links_pages = pager_block.locator(config.PAGER_PAGE).all()     
        for link in links_pages:
            href = link.get_attribute('href')
            link_page = href if href.startswith('https:') else config.BASE_URL + href
            number_page = link.inner_text()
            
            try:
                page.goto(link_page)
            except:
                logger.warning(f'Страница {number_page} не загружена.')
                continue

            page.wait_for_selector(config.RESULTS_CONTAINER, state='visible')
            vacancies = parse_page(page)
            all_vacancies += vacancies
            page.wait_for_timeout(1500)
    else:
        vacancies_page = parse_page(page)
        all_vacancies += vacancies_page

    return all_vacancies