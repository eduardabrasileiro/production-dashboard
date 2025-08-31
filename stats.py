import csv

def calculate_stats(csv_lines):
    reader = csv.reader(csv_lines)
    next(reader)  # Skip header
    production = []
    for row in reader:
        day, quantity = row
        production.append(int(quantity))

    total = sum(production)
    average = total / len(production)
    max_day = production.index(max(production)) + 1

    return {
        'total': total,
        'average': average,
        'max_day': max_day
    }