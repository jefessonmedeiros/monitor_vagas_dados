# Monitor e Analisador de Vagas de Dados (ETL com Python + SQL)

Pipeline simples de **ETL (Extração, Transformação e Carga)** construído em Python e SQLite para processar registros brutos de vagas de tecnologia, aplicar regras de qualidade de dados e gerar métricas analíticas via SQL.

## O Problema Resolvido
Dados coletados de fontes externas frequentemente chegam despadronizados, com espaços extras, letras maiúsculas/minúsculas misturadas, campos ausentes e registros duplicados. Este projeto automatiza a limpeza desses dados antes de armazená-los em um banco relacional para análise.

## O que o Pipeline Faz
1. **Extração:** Lê os registros brutos de um arquivo estruturado (`vagas_brutas.json`).
2. **Transformação e Qualidade de Dados:**
   - Remove espaços desnecessários e padroniza capitalização (`cargo`, `empresa` e `modalidade`).
   - Descarta registros inválidos sem cargo ou sem empresa informada.
   - Remove vagas duplicadas com base em chave única (`cargo + empresa + modalidade`).
   - Trata salários nulos (`None`) convertendo-os para `0.0` sem distorcer o cálculo de médias reais.
3. **Carga:** Grava os registros tratados em uma tabela relacional SQLite (`vagas.db`).
4. **Análise SQL:** Agrupa as vagas por cargo (`GROUP BY`), contabiliza o volume (`COUNT`) e calcula a média salarial real (`AVG` + `CASE WHEN`).

## Estrutura do Projeto
```text
monitor-vagas-dados/
├── .gitignore
├── README.md
├── analise_vagas.py
└── vagas_brutas.json
```

## Tecnologias Utilizadas
- Python 3 (`json` e `sqlite3`)
- SQL (SQLite)

## Como Executar Localmente
1. Clone este repositório:
   ```bash
   git clone [https://github.com/jefesssonmedeiros/monitor-vagas-dados.git](https://github.com/jefesssonmedeiros/monitor-vagas-dados.git)
   cd monitor-vagas-dados
   ```
2. Execute o pipeline:
   ```bash
   python analise_vagas.py
   ```