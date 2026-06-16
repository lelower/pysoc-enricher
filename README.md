# PySOC Enricher 🛡️

Um script automatizado em Python desenvolvido para analistas de SOC (Security Operations Center). Ele realiza o mapeamento (parsing) de arquivos de log de firewalls/sistemas e enriquece os endereços IP públicos encontrados utilizando a API de Threat Intelligence do **AbuseIPDB**.

O objetivo principal é acelerar a triagem de alertas, separando tráfego legítimo ou interno de possíveis ameaças ativas na internet.

## 🚀 Funcionalidades

* **Parsing de Logs:** Extração automatizada de endereços IP únicos utilizando Expressões Regulares (Regex).
* **Filtro de Rede Interna:** Ignora IPs privados (como escopos `192.168.x.x`) para otimizar o uso da API.
* **Enriquecimento com Threat Intel:** Consulta em tempo real no AbuseIPDB para coletar o *Abuse Confidence Score*, total de reportes e país de origem.
* **Alertas Visuais:** Classificação dinâmica no terminal indicando IPs seguros ou alertas de criticidade.

## 🛠️ Tecnologias Utilizadas

* Python 3.x
* Expressões Regulares (`re`)
* Biblioteca `requests` (Integração HTTP/API)
* Biblioteca `pathlib` (Manipulação eficiente de caminhos de arquivos)

## 📦 Como Executar o Projeto

1. Clone o repositório:
```bash
   git clone [https://github.com/SEU_USUARIO/pysoc-enricher.git](https://github.com/SEU_USUARIO/pysoc-enricher.git)
   cd pysoc-enricher