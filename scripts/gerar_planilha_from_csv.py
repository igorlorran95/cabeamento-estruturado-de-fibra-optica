# Script simples que lê plano_de_cabos.csv e gera um resumo (exemplo)
import csv
from pathlib import Path

base = Path(__file__).resolve().parents[1]
plano = base / 'exemplos' / 'plano_de_cabos.csv'
out = base / 'bom' / 'BOM-from-plano.csv'

def gerar():
    pontos = []
    with open(plano, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            pontos.append(row)
    # Exemplo simples: contar pontos
    with open(out, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['total_pontos']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow({'total_pontos': len(pontos)})
    print('BOM gerado em', out)

if __name__ == '__main__':
    gerar()
