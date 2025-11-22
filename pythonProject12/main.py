import logging
import datetime


def setup_logger(log_file_name="user_actions_log.txt", log_level=logging.INFO):
    logger = logging.getLogger('UserActivityLogger')
    logger.setLevel(log_level)

    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(name)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        file_handler = logging.FileHandler(log_file_name, encoding='utf-8')
        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger


LOG_FILE = "attack_report_log.txt"
logger = setup_logger(LOG_FILE, logging.INFO)

def user_login(username):
    """Імітація входу користувача."""
    logger.info(f"Користувач '{username}' успішно увійшов у систему.")

def data_processing_event(data_size):
    """Імітація обробки даних."""
    logger.debug(f"Початок обробки даних: {data_size} MB (DEBUG рівень)")
    logger.info(f"Обробка даних завершена. Розмір: {data_size} MB.")

def button_click(button_name):
    """Імітація кліку на кнопку."""
    logger.info(f"Натиснуто кнопку: '{button_name}'.")

def configuration_error(setting):
    """Імітація помилки """
    logger.error(f"Критична помилка конфігурації: Не вдалося завантажити налаштування для '{setting}'.")

def check_suspicious_activity(user_input):
    """Імітація перевірки потенційно небезпечної дії."""
    if "DROP TABLE" in user_input.upper():
        logger.warning(f"ПІДОЗРІЛА АКТИВНІСТЬ: Виявлено потенційно шкідливий запит: '{user_input[:20]}...'.")
    else:
        logger.info(f"Введені дані користувача: '{user_input[:50]}...'.")


if __name__ == "__main__":
    print(f"АНАЛІЗ ЗВІТІВ ПРО АТАКИ")
    print(f"Логи записуються у файл: {LOG_FILE}")
    print("-" * 50)

    user_login("Admin_UA")

    button_click("Звіт_Про_Атаки")

    data_processing_event(1024)

    check_suspicious_activity("SELECT * FROM users; DROP TABLE accounts;")

    check_suspicious_activity("Отримано дані за останній місяць.")

    configuration_error("Database_Connection_String")

    print("Тестування завершено")
