# Pipeline de Vendas da Loja

Projeto da aula de Git/GitHub do curso **Data Analyst - CESAE**.

## Objetivo
Construir um pipeline simples de análise de vendas de uma loja:
1. Recolher os dados de vendas;
2. Limpar e transformar os dados;
3. Analisar e apresentar resultados.

## Estrutura
```
src/        código: config.py, processamento_lote.py, main_lote.py
            (faltam: carregar_dados, limpeza, transformacao, analise, validacao, exportacao — estão no PC do CESAE)
dados/
  entrada/  CSV a processar
  saida/    resultados (uma subpasta por CSV)
  controlo/ ficheiros_processados.json (CSV já tratados)
docs/       texto original da aula
```

## Executar
```
python src/main_lote.py
```
