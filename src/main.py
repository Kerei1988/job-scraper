import logging

from parser_hh import browser_initialization, parse_all_pages
from serializer import save_to_csv


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
    )

logger = logging.getLogger(__name__)



def main():

    p, browser = None, None
    
    try:
        vacancy = input('Введите требуюмую вакансию для парсинга: ')
        logger.info(f'Запуск парсинга по вакансии - {vacancy}')

        p, browser, page = browser_initialization(vacancy)
        logger.info(f'Браузер запущен, начинаем парсинг.')

        vacancies = parse_all_pages(page=page)
        logger.info(f'Собрано вакансий: {len(vacancies)}')

        save_to_csv(vacancies=vacancies, filename=f'vacancies_{vacancy}.csv')
        logger.info(f'Парсинг окончен, браузер закрыт.')

    except KeyboardInterrupt:
        logger.warning('Запуск прерван пользователем.')
    
    except Exception as e:
        logger.error(f'Критическая ошибка - {e}')
    
    finally:
        if browser:
            browser.close()
        if p:
            p.stop()


if __name__ == '__main__':
    main()