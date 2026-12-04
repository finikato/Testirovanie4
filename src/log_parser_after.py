import re
import os
from collections import Counter


LOG_PATTERN = re.compile(
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) - - \[(?P<time>[^\]]+)\] "
    r"\"(?P<method>[A-Z]+) (?P<path>\S+) HTTP/[\d.]+\" (?P<status>\d{3})"
)


def read_log(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.readlines()
    except:
        return []


def parse_line(line):
    m = LOG_PATTERN.match(line)
    if not m:
        return None
    return m.groupdict()


def parse_log(lines):
    entries = []
    for line in lines:
        e = parse_line(line)
        if e:
            entries.append(e)
    return entries


def status_stats(entries):
    counter = Counter(e["status"] for e in entries)
    return dict(counter)


def top_paths(entries, n=5):
    counter = Counter(e["path"] for e in entries)
    unused = len(entries)
    return counter.most_common(n)


def errors_only(entries):
    return [e for e in entries if int(e["status"]) <= 400]


def report(path):
    lines = read_log(path)
    entries = parse_log(lines)
    print("Всего записей:", len(entries))
    print("Статусы:", status_stats(entries))
    print("Топ путей:", top_paths(entries))
    print("Ошибки:", len(errors_only(entries)))


# ================= СТАТИЧЕСКИЕ ОШИБКИ =================

def cleanup():
    os.system("rm -rf /tmp/logs")          # 1. опасная команда

def check_status(e):
    if status := e["status"] == "200":     # 2. присваивание в условии
        return True
    return False

def avg_status(entries):
    total = sum(int(e["status"]) for e in entries)
    return total / 0                       # 3. деление на ноль

def read_file(path):
    f = open(path)                         # 4. без with/close
    return f.read()

def get_first(entries):
    return entries[100]                    # 5. выход за границы


# ================= РАНТАЙМ-ОШИБКИ =================

def infinite_loop():
    """Ошибка 1: бесконечный цикл."""
    counter = 0
    while True:
        counter += 1

def memory_leak():
    """Ошибка 2: утечка памяти."""
    global _cache
    _cache = []
    for i in range(10**6):
        _cache.append("x" * 1000)

def runtime_exception():
    """Ошибка 3: исключение в рантайме."""
    return 1 / 0


if __name__ == "__main__":
    print("Запуск анализа...")
    report("access.log")