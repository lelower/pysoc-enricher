import re
from pathlib import Path

def extrair_ips(arquivo_log):
    """Lê um arquivo e extrai todos os IPs encontrados."""
    caminho = Path(arquivo_log)
    
    if not caminho.exists():
        return f"Erro: O arquivo {arquivo_log} não foi encontrado."

    with caminho.open('r') as f:
        conteudo = f.read()
        
    # Extração eficiente usando set() para evitar duplicatas
    ips = re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', conteudo)
    return list(set(ips))

if __name__ == "__main__":
    # Usamos apenas o nome do arquivo, pois ele está na mesma pasta do script
    arquivo_alvo = r"C:\Users\Bucaneiro\Documents\VScode\Python\pysoc-enricher\mock_firewall.log"
    
    resultado = extrair_ips(arquivo_alvo)
    
    print(f"IPs encontrados: {resultado}")