# To-Do Manager with File Storage

A command-line to-do app that keeps your tasks in a JSON file, so they're still there after you close the program.

## Requirements

- Python 3.10 or newer

## How to run

```
py to_do.py
```

(On Mac/Linux, use `python3 to_do.py`.)

The program reads and writes `tasks.json` in the same folder. To start with example data, copy `sample_tasks.json` to `tasks.json`.

## Commands

| Command | What it does | Example |
|---|---|---|
| `add <title> [YYYY-MM-DD]` | Adds a task. The due date is optional. | `add Read the book 2026-12-11` |
| `list` | Shows all tasks. Pending tasks come first, sorted by due date. Tasks with no date go last. | `list` |
| `done <id>` | Marks a task as done. | `done 4` |
| `delete <id>` | Deletes a task. | `delete 3` |
| `quit` | Saves and exits. | `quit` |

## Output format

```
- [ ] 4: Pay the hostel mess bill (due 2026-12-08)
- [x] 5: Call home
```

`[ ]` is pending, `[x]` is done.

## Error handling

- **Invalid date:** dates must be real and in `YYYY-MM-DD` format, for example `2026-02-30` is rejected.
- **Unknown id:** `done 99` or `delete 99` prints "No task with id 99."
- **Non-numeric id:** `delete abc` prints a usage hint.
- **Missing file:** the program starts with an empty list.
- **Damaged file:** the program prints a warning and starts with an empty list. The next save replaces the damaged file.

## Project files

- `to_do.py`: the program
- `sample_tasks.json`: example data to copy to `tasks.json`
- `README.md`: this file