# My Python Learning Path

This repository tracks my progress as I learn Python.
Along the way, I'm also learning Git and GitHub.

## How it works

My main resource is *Python Crash Course, 3rd Edition* by Eric Matthes.
To put what I learn into practice, I:

- solve every exercise from the book in the (`pcc`) directory
- work on **ladder** (`calibration/ladder.py`), a challenge made by my tutor.

Files in `pcc` follow the pattern `/chapter_<NN>/<exercise_name>.py`.
For example, `pcc/chapter_01/hello_world.py` is chapter 1, exercise: hello world.

## How to run the code
**Requires Python 3.12.7 (untested on above/later versions)**

From the repository root:

macOs/Linux
```bash
python3 pcc/chapter_<NN>/<exercise_name>.py
#e.g. Chapter 1, excercise: hello world
#python3 pcc/chapter_01/hello_world.py

python3 calibration/ladder.py
```

Windows
```powershell
py pcc\chapter_<NN>\<exercise_name>.py
#e.g. Chapter 1, exercise: hello world
#py pcc\chapter_01\hello_world.py
py calibration\ladder.py
```

