# Roda o gabarito e calcula as métricas (VERSAO e MODO no topo)

import importlib
from pathlib import Path

import pandas as pd
from groq import APIConnectionError, Groq, InternalServerError, RateLimitError

from buscar import buscar, carregar_recursos
from responder import responder

VERSAO = "v1"
MODO = "baseline"
TOP_K = 5
INCLUIR_CONTRAEXEMPLOS = True
LIMITE_POR_TIPO = None

CAMINHO_GABARITO = Path(__file__).parent / "avaliacao" / "gabarito.csv"
PASTA_RESULTADOS = Path(__file__).parent / "resultados"


def calcular_metricas_linha(
    tipo: str,
    fonte_esperada: str,
    ids_recuperados: list[str],
    consta_gerado: bool,
    fontes_citadas: list[str],
    modo: str,
) -> dict:
    """
    Calcula métricas objetivas de recuperação, citação e aterramento/abstenção para uma pergunta.
    """

    if tipo != "fora_do_manual":
        consta_esperado = True
    else:
        consta_esperado = False

    acerto_consta = consta_gerado == consta_esperado

    if modo == "baseline":
        return {
            "hit_recuperacao": None,
            "hit_citacao": None,
            "acerto_consta": acerto_consta,
        }

    if tipo == "fora_do_manual":
        return {
            "hit_recuperacao": None,
            "hit_citacao": len(fontes_citadas) == 0,
            "acerto_consta": acerto_consta,
        }

    codigos_certos = set(fonte_esperada.split("|"))
    achou_na_busca = bool(codigos_certos & set(ids_recuperados))
    citou_certo = bool(codigos_certos & set(fontes_citadas))

    return {
        "hit_recuperacao": achou_na_busca,
        "hit_citacao": citou_certo,
        "acerto_consta": acerto_consta,
    }


def executar_avaliacao() -> None:
    """
    Executa o gabarito configurado, registra falhas de API separadas e salva os resultados.
    """
    df = pd.read_csv(CAMINHO_GABARITO, keep_default_na=False)

    if LIMITE_POR_TIPO is not None:
        df = df.groupby("tipo", sort=False).head(LIMITE_POR_TIPO)

    modulo_prompt = importlib.import_module(f"prompts.{VERSAO}")
    cliente = Groq()

    if MODO == "rag":
        embeddings, trechos, modelo_emb = carregar_recursos()

    registros = []

    for _, linha in df.iterrows():
        ids_recuperados = []
        recuperados = None

        if MODO == "rag":
            recuperados = buscar(
                linha["pergunta"],
                embeddings,
                trechos,
                modelo_emb,
                TOP_K,
                incluir_contraexemplos=INCLUIR_CONTRAEXEMPLOS,
            )

            for trecho in recuperados:
                ids_recuperados.append(trecho["id"])

        try:
            resp = responder(
                linha["pergunta"],
                cliente,
                modo=MODO,
                trechos_recuperados=recuperados,
                system_prompt_rag=modulo_prompt.SYSTEM_PROMPT_RAG,
                system_prompt_baseline=modulo_prompt.SYSTEM_PROMPT_BASELINE,
            )
            metricas = calcular_metricas_linha(
                linha["tipo"],
                linha["fonte_esperada"],
                ids_recuperados,
                resp.consta_no_manual,
                resp.fontes,
                MODO,
            )

            registros.append(
                {
                    "id": linha["id"],
                    "tipo": linha["tipo"],
                    "pergunta": linha["pergunta"],
                    "fonte_esperada": linha["fonte_esperada"],
                    "ids_recuperados": "|".join(ids_recuperados),
                    "consta_no_manual": resp.consta_no_manual,
                    "fontes_citadas": "|".join(resp.fontes),
                    "resposta_esperada": linha["resposta_esperada"],
                    "resposta_gerada": resp.resposta,
                    "status_api": "ok",
                    "erro_api": "",
                    **metricas,
                }
            )
        except (RateLimitError, APIConnectionError, InternalServerError) as erro:
            registros.append(
                {
                    "id": linha["id"],
                    "tipo": linha["tipo"],
                    "pergunta": linha["pergunta"],
                    "fonte_esperada": linha["fonte_esperada"],
                    "ids_recuperados": "|".join(ids_recuperados),
                    "consta_no_manual": None,
                    "fontes_citadas": "",
                    "resposta_esperada": linha["resposta_esperada"],
                    "resposta_gerada": "",
                    "status_api": "erro_api",
                    "erro_api": str(erro),
                    "hit_recuperacao": None,
                    "hit_citacao": None,
                    "acerto_consta": None,
                }
            )

    PASTA_RESULTADOS.mkdir(parents=True, exist_ok=True)
    arquivo_csv = PASTA_RESULTADOS / f"{VERSAO}_{MODO}.csv"
    df_final = pd.DataFrame(registros)
    df_final.to_csv(arquivo_csv, index=False, encoding="utf-8")

    df_validas = df_final[df_final["status_api"] == "ok"]
    erros_api = len(df_final) - len(df_validas)

    print(f"=== Resultado ({VERSAO} | {MODO}) ===")
    print(
        f"Total: {len(df_final)} | Sucesso API: {len(df_validas)} | Falhas API: {erros_api}"
    )
    if len(df_validas) > 0:
        print(f"Acerto consta_no_manual: {df_validas['acerto_consta'].mean():.1%}")
        if MODO == "rag":
            print(
                f"Hit Rate Recuperação: {df_validas['hit_recuperacao'].dropna().mean():.1%}"
            )
            print(
                f"Hit Rate Citação:     {df_validas['hit_citacao'].dropna().mean():.1%}"
            )
    print(f"Salvo em: {arquivo_csv}")


if __name__ == "__main__":
    executar_avaliacao()
