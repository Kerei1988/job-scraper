import logging

from search_parser import browser_initialization, parse_all_pages
from storage import save_to_csv


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
    )

logger = logging.getLogger(__name__)


def main():
    

    vacancy = input('Введите требуюмую вакансию для парсинга: ')
    logger.info(f'Запуск парсинга по вакансии - {vacancy}')

    try:
        p, browser, page = browser_initialization(vacancy)
        logger.info(f'Браузер запущен, начинаем парсинг.')
    except Exception as e:
        return logger.error(f'Ошибка запуска - {e}')

    vacancies = parse_all_pages(page=page)
    logger.info(f'Собрано вакансий: {len(vacancies)}')

    save_to_csv(vacancies=vacancies)
    logger.info(f'Рузультаты сохранены в файл - vacancies.csv')

    browser.close()
    logger.info(f'Парсинг окончен, браузер закрыт.')

    p.stop()


if __name__ == '__main__':
    main()