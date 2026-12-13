# f-bot

A learning project: a simple bot for automatic file processing, with logging and error handling.

## What it does
- Takes files from the `input` folder
- Processes each file
- Moves successfully processed files to `done`
- Moves files that failed (for example, empty files) to `manual_review`
- Writes every action to a log file, `bot.log`

## Requirements
- Python 3.11+

## How to run
1. Clone the repository:
   ```
   git clone https://github.com/saidasalmanova6/f-bot.git
   cd f-bot
   ```
2. Create an `input` folder and put some files in it.
3. Run the bot:
   ```
   python bot.py
   ```

The `done` and `manual_review` folders are created automatically on the first run.

## Project structure
```
f-bot/
├── bot.py        # main script
├── README.md
└── .gitignore
```

## Roadmap
- [ ] OCR to read scanned documents
- [ ] Extract fields (date, amount, name) with an LLM
- [ ] Save results to a database (SQLite)
- [ ] Run on a schedule with Windows Task Scheduler
