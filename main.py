# One-line keys locked inside excuse: exactly 100 chars, 1 line, no trailing newline
from pathlib import Path; TEXT = 'They locked themselves inside to dodge another 6 a.m. alarm, and honestly, I respect the commitment.'; Path('/output').mkdir(parents=True, exist_ok=True); Path('/output/entry.txt').write_text(TEXT, encoding='utf-8'); print(TEXT)
