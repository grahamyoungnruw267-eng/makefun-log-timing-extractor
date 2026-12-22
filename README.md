# Smallest Log Timing Extractor

Python 3.13 program: reads log lines from stdin and writes the total of millisecond values marked took=<n>ms.

Run: `printf 'a took=12ms\nb\nc took=3ms\n' | python3 main.py` -> 15
