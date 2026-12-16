from pathlib import Path

# Function that reduces a number to a single digit
def lucky_number(date):
    while len(date) > 1:
        date = str(sum(int(digit) for digit in date))
    return date

# Folder where this program is saved
folder = Path(__file__).parent

# Read the date from input.txt
date = (folder / 'input.txt').read_text(encoding='utf-8-sig').strip()

# Write the result to output.txt
(folder / 'output.txt').write_text(lucky_number(date), encoding='utf-8')