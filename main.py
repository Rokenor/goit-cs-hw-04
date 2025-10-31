import os
from threading_search import run_threading_search
from multiprocessing_search import run_multiprocessing_search

# Глобальні налаштування
FILE_DIR = "test_files"
KEYWORDS_TO_SEARCH = ["Python", "concurrency", "parallelism"]
NUM_WORKERS = 4 # Кількість потоків/процесів для запуску

def main():
    '''Головна функція'''

    # Отримуємо список усіх файлів у директорії
    try:
        all_files = [os.path.join(FILE_DIR, f) for f in os.listdir(FILE_DIR) if f.endswith('.txt')]
        if not all_files:
            print(f"Помилка: Не знайдено файлів у директорії '{FILE_DIR}'")
            return
        print(f"Знайдено {len(all_files)} файлів для аналізу")
    except FileNotFoundError:
        print(f"Помилка: Директорію '{FILE_DIR}' не знайдено")
        return
    
    print(f"{'-'*40}\n")
    # Виконання

    # Багатопотокова версія
    threading_results = run_threading_search(all_files, KEYWORDS_TO_SEARCH, NUM_WORKERS)
    print("\nРезультати багатопотокового пошуку (Threading):")
    for key, val in threading_results.items():
        print(f" - {key}: знайдено у {val}")
    print(f"{'-'*40}\n")

    # Багатопроцесорна версія
    multiprocessing_results = run_multiprocessing_search(all_files, KEYWORDS_TO_SEARCH, NUM_WORKERS)
    print("\nРезультати багатопроцесорного пошуку (Multiprocessing):")
    for key, val in multiprocessing_results.items():
        print(f" - {key}: знайдено у {val}")
    print(f"{'-'*40}\n")

if __name__ == "__main__":
    main()