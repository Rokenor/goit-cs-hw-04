import threading
import time
from collections import defaultdict

def _search_in_files_thread(file_chunk, keywords, global_results, lock):
    '''Функція, яку виконуватиме кожен потік для пошуку ключових слів у файлах'''
    local_results = defaultdict(list)
    for filepath in file_chunk:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

                for keyword in keywords:
                    if keyword in content:
                        local_results[keyword].append(filepath)

        except FileNotFoundError:
            print(f"[Thread] Помилка: Файл не знайдено {filepath}")
        except IOError as e:
            print(f"[Thread] Помилка читання файлу {filepath}: {e}")
        except Exception as e:
            print(f"[Thread] Невідома помилка з файлом {filepath}: {e}")

    # Безпечно оновлюємо глобальний словник
    with lock:
        for keyword, files in local_results.items():
            global_results[keyword].extend(files)

def run_threading_search(file_list, keywords_to_search, num_workers):
    '''Функція пошуку з використанням потоків'''
    print(f"Запуск багатопотокового пошуку з {num_workers} потоками...")
    start_time = time.perf_counter()

    thread_global_result = defaultdict(list)
    results_lock = threading.Lock()

    threads = []
    # Розділяємо список файлів на частини для кожного потоку
    chunks = [file_list[i::num_workers] for i in range(num_workers)]

    for i in range(num_workers):
        if chunks[i]:
            thread = threading.Thread(
                target=_search_in_files_thread,
                args=(chunks[i], keywords_to_search, thread_global_result, results_lock))
            threads.append(thread)
            thread.start()

    # Очікуємо завершення всіх потоків
    for thread in threads:
        thread.join()

    end_time = time.perf_counter()
    print(f"Багатопотоковий час: {end_time - start_time:.4f} секунд")

    # Повертаємо копію результату у вигляді звичайного dict
    return dict(thread_global_result)
