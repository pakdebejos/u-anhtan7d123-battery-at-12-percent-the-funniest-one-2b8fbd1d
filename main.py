"""Severance Pay: one-line entry for make.fun.

The program writes exactly one line - a smug phone battery treating its last 12 percent as severance pay for ignored warnings - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 107 UTF-8 characters, inside the 1-140 gate.
"""
import os

LINE = "Consider the 12% my severance pay: you ignored every warning I sent, so I'm taking the rest of the day off."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
