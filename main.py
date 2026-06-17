import re
import requests
from pathlib import Path

# Substitua o texto abaixo pela chave que você copiou do site do AbuseIPDB!
MINHA_API_KEY = "4a86dab5bb6b9eeff68374c2918e98f6810f78589c5160b90194610cfa3b26b1bc0a136e6ef4ffb3"

def extrair_ips(arquivo_log):
    """Lê o arquivo de log e retorna uma lista de IPs únicos."""
    caminho = Path(arquivo_log)
    if not caminho.exists():
        return []
    with caminho.open('r') as f:
        conteudo = f.read()
    ips = re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', conteudo)
    return list(set(ips))

def verificar_reputacao_ip(ip, api_key):
    """Consulta a API do AbuseIPDB para verificar a reputação do IP."""
    url = 'https://api.abuseipdb.com/api/v2/check'
    
    # Parâmetros que a API do AbuseIPDB exige
    parametros = {
        'ipAddress': ip,
        'maxAgeInDays': '90'
    }
    
    # Cabeçalho da requisição com a sua chave de segurança
    headers = {
        'Accept': 'application/json',
        'Key': api_key
    }
    
    try:
        # Faz a chamada HTTP GET para a API
        resposta = requests.get(url, headers=headers, params=parametros)
        
        if resposta.status_code == 200:
            dados = resposta.json()
            # Extrai as informações mais importantes que a API devolveu
            resultado = {
                "ip": dados['data']['ipAddress'],
                "score_malicioso": dados['data']['abuseConfidenceScore'], # De 0 a 100%
                "total_reportes": dados['data']['totalReports'],
                "pais": dados['data']['countryCode'],
                "is_publico": not dados['data']['isPublic']
            }
            return resultado
        else:
            return {"ip": ip, "erro": f"Erro na API (Status {resposta.status_code})"}
            
    except Exception as e:
        return {"ip": ip, "erro": str(e)}

if __name__ == "__main__":
    arquivo_alvo = r"C:\Users\Bucaneiro\Documents\VScode\Python\pysoc-enricher\mock_firewall.log"
    ips_encontrados = extrair_ips(arquivo_alvo)
    
    print(f"[*] IPs detectados no log: {ips_encontrados}")
    print("[*] Iniciando o enriquecimento com o AbuseIPDB...\n")
    
    # Passa por cada IP encontrado e faz a checagem
    for ip in ips_encontrados:
        # Pula IPs de rede interna (como 192.168.x.x), pois a API só checa IPs públicos da internet
        if ip.startswith("192.168."):
            print(f"🏠 IP {ip.ljust(15)} | Ignorado (Rede Interna/Local)")
            continue
            
        info_ip = verificar_reputacao_ip(ip, MINHA_API_KEY)
        
        # Se o score de abuso for maior que 0, acende um alerta
        if info_ip.get("score_malicioso", 0) > 0:
            print(f"🚨 ALERT  {ip.ljust(15)} | Chance de Abuso: {info_ip['score_malicioso']}% | Reportes: {info_ip['total_reportes']} | País: {info_ip['pais']}")
        else:
            print(f"✅ SEGURO {ip.ljust(15)} | Chance de Abuso: 0% (IP limpo ou confiável)")