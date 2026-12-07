"""
Configuração do projeto: caminhos das pastas e ficheiros usados pelo pipeline.

Todos os outros módulos importam daqui, assim se uma pasta mudar
só é preciso alterar este ficheiro.
"""

from pathlib import Path  # Path trata caminhos de forma igual em Windows/Linux/Mac


# Pasta principal do projeto.
# __file__ = este ficheiro (src/config.py); .parent = pasta src; .parent outra vez = raiz do projeto.
# (Na aula o config.py estava na raiz, por isso lá bastava um .parent.)
PASTA_PROJETO = Path(__file__).resolve().parent.parent

# Versão antiga (um só ficheiro CSV) — mantida comentada como referência
# FICHEIRO_ENTRADA = PASTA_PROJETO / "dados" / "entrada" / "Vendas_de_uma_loja.csv"

# Pasta onde são colocados os ficheiros CSV a processar
PASTA_ENTRADA = PASTA_PROJETO / "dados" / "entrada"

# Pasta onde ficam os resultados exportados
PASTA_SAIDA = PASTA_PROJETO / "dados" / "saida"

# Pasta onde é guardado o histórico de processamento
PASTA_CONTROLO = PASTA_PROJETO / "dados" / "controlo"

# Ficheiro JSON que regista os CSV já processados (para não os repetir)
FICHEIRO_CONTROLO = PASTA_CONTROLO / "ficheiros_processados.json"
