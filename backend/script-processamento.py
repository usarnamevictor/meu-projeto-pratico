# Script de exemplo de ETL
import csv

with open('../dados/exemplo-banco.csv', newline='') as csvfile:
    reader = csv.reader(csvfile)
    header = next(reader)
    for row in reader:
        produto = row[0].strip()
        quantidade = int(row[1])
        valor_unitario = int(row[2])
        total = quantidade * valor_unitario
        print(f'{produto}: {total}')
