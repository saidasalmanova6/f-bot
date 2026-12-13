import logging
import shutil
from pathlib import Path

INPUT = Path("input")
DONE = Path("done")
REVIEW = Path("manual_review")

for folder in (INPUT, DONE, REVIEW):
    folder.mkdir(exist_ok=True)

logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8",
)

def process_file(path: Path):
    # Здесь потом будет OCR и LLM
    if path.stat().st_size == 0:
        raise ValueError("Пустой файл")
    logging.info(f"Обработан: {path.name}")

def main():
    logging.info("Бот запущен")
    for file in INPUT.iterdir():
        try:
            process_file(file)
            shutil.move(str(file), DONE / file.name)
        except Exception as e:
            logging.error(f"Ошибка в {file.name}: {e}")
            shutil.move(str(file), REVIEW / file.name)
    logging.info("Бот завершил работу")

if __name__ == "__main__":
    main()