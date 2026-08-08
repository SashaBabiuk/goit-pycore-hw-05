from collections import defaultdict
from collections import Counter
import sys

def parse_log_line(line: str) -> dict:
    date, time, level, message = line.split(maxsplit=3)

    return {
        "date": date,
        "time": time,
        "level": level,
        "message": message,
    }

def load_logs(file_path: str) -> list:
    logs_info = []

    try:
        with open(file_path) as fp:
            for log_line in fp.readlines():
                logs_info.append(parse_log_line(log_line))

    except FileNotFoundError:
        print(f"File '{file_path}' not found.")
        return []
    except OSError as e:
        print(f"An error occurred while reading the file: {e}")
        return []
    
    return logs_info

def filter_logs_by_level(logs: list, level: str) -> list:
    return list(
        filter(
            lambda log: log.get("level", "").lower() == level.lower(),
            logs
        )
    )

def count_logs_by_level(logs: list) -> dict:
    return dict(Counter(log["level"] for log in logs))

def display_log_counts(counts: dict):
    print(f"{'Рівень логування':<18} | {'Кількість':<10}")
    print("-" * 31)

    for level, count in counts.items():
        print(f"{level:<18} | {count:<10}")

def main():
    logs = load_logs(sys.argv[1])
    display_log_counts(count_logs_by_level(logs))

    if len(sys.argv) > 2:
        print(f"Деталі логів для рівня {sys.argv[2]}:")

        for log in filter_logs_by_level(logs, sys.argv[2]):
            print(
                f"{log['date']} {log['time']} {log['level']} {log['message']}",end=""
            )

if __name__ == "__main__":
    main()
