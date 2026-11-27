import json
import sqlite3


def carregar_json(caminho_arquivo):
    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def limpar_vagas(lista_bruta):
    vagas_limpas = []
    registros_vistos = set()

    for item in lista_bruta:
        cargo = (item.get("cargo") or "").strip().title()
        empresa = (item.get("empresa") or "").strip().title()
        modalidade = (item.get("modalidade") or "Nao Informado").strip().title()
        salario = item.get("salario")

        if not cargo or not empresa:
            continue

        chave = (cargo, empresa, modalidade)
        if chave in registros_vistos:
            continue
        registros_vistos.add(chave)

        salario_tratado = float(salario) if salario is not None else 0.0
        vagas_limpas.append((cargo, empresa, modalidade, salario_tratado))

    return vagas_limpas


# 1. Extrai do JSON e transforma/limpa
vagas_brutas = carregar_json("vagas_brutas.json")
dados_tratados = limpar_vagas(vagas_brutas)

# 2. Carrega no banco SQLite
conexao = sqlite3.connect("vagas.db")
cursor = conexao.cursor()

cursor.execute("DELETE FROM vagas")
cursor.executemany("""
INSERT INTO vagas (cargo, empresa, modalidade, salario_mensal)
VALUES (?, ?, ?, ?)
""", dados_tratados)
conexao.commit()

# 3. Consulta analitica com GROUP BY, COUNT e AVG
cursor.execute("""
SELECT
    cargo,
    COUNT(*) AS total_vagas,
    ROUND(AVG(CASE WHEN salario_mensal > 0 THEN salario_mensal END), 2) AS media_salarial
FROM vagas
GROUP BY cargo
ORDER BY media_salarial DESC
""")

print("Resumo por cargo (total de vagas e media salarial):")
for cargo, total, media in cursor.fetchall():
    print(f"Cargo: {cargo} | Vagas: {total} | Media Salarial: R$ {media}")

conexao.close()