import multiprocessing
import time
from collections import defaultdict

def _search_in_files_process(file_chunk, keywords, return_queue):
    '''Функція, яку виконуватиме кожен процес для пошуку ключових слів у файлах'''
    local_results = defaultdict(list)
    for filepath in file_chunk:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

                for keyword in keywords:
                    if keyword in content:
                        local_results[keyword].append(filepath)

        except FileNotFoundError:
            print(f"[Process] Помилка: Файл не знайдено {filepath}")
        except IOError as e:
            print(f"[Process] Помилка читання файлу {filepath}: {e}")
        except Exception as e:
            print(f"[Process] Невідома помилка з файлом {filepath}: {e}")

    # Відправляємо локальні результати назад до головного процесу
    return_queue.put(local_results)

def run_multiprocessing_search(file_list, keywords_to_search, num_workers):
    # Функція пошуку з використанням процесів
    print(f"Запуск багатопроцесорного пошуку з {num_workers} процесами...")
    start_time = time.perf_counter()

    processes = []
    reqult_queue = multiprocessing.Queue()

    # Розділяємо список файлів на частини для кожного процесу
    chunks = [file_list[i::num_workers] for i in range(num_workers)]

    for i in range(num_workers):
        if chunks[i]:
            process = multiprocessing.Process(
                target=_search_in_files_process,
                args=(chunks[i], keywords_to_search, reqult_queue))
            processes.append(process)
            process.start()

    # Збираємо результати з черги
    final_results = defaultdict(list)
    for _ in range(len(processes)):
        local_result = reqult_queue.get()
        for keyword, files in local_result.items():
            final_results[keyword].extend(files)

    # Очікуємо завершення всіх процесів
    for process in processes:
        process.join()

    end_time = time.perf_counter()
    print(f"Багатопроцесорний час: {end_time - start_time:.4f} секунд")

    # Повертаємо копію результату у вигляді звичайного dict
    return dict(final_results)