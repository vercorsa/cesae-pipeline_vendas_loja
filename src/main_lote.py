"""
Ficheiro principal do processamento em lote.

Inicia o processamento de todos os ficheiros CSV
existentes na pasta dados/entrada.

Executar a partir da raiz do projeto:
    python src/main_lote.py
"""

# Importar a função que percorre e processa todos os CSV
from processamento_lote import executar_pipeline_lote

# Só executa quando o ficheiro é corrido diretamente
# (não quando é importado por outro módulo)
if __name__ == "__main__":
    executar_pipeline_lote()
