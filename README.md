# My Python Learning Path

This repository tracks my progress as I learn Python.
Along the way, I'm also learning Git and GitHub.

## How it works

My main resource is *Python Crash Course, 3rd Edition* by Eric Matthes.
To put what I learn into practice, I:

- solve every exercise from the book in the (`pcc`) directory
- work on **ladder** (`calibration/ladder.py`), a challenge made by my tutor.

Files in `pcc` follow the pattern `pcc/chapter_<NN>/<program_name>.py`, where <NN> is the two-digit chapter number.
For example, `pcc/chapter_01/hello_world.py` is the example program from chapter 1

## How to run the code
**Python 3.12 or later (tested on 3.12.7)**

From the repository root, run any file in `pcc` with `python3 pcc/chapter_<NN>/<program_name>.py` on macOS/Linux, or `py pcc\chapter_<NN>\<program_name>.py` on Windows:

For example, to run the chapter 1 example program and ladder:

macOs/Linux
```bash
python3 pcc/chapter_01/hello_world.py
python3 calibration/ladder.py
```

Windows
```powershell
py pcc\chapter_01\hello_world.py
py calibration\ladder.py
```

