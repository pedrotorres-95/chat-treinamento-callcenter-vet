# Roda o gabarito e calcula as métricas (VERSAO e MODO no topo)

import importlib
import json
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from groq import (
    APIConnectionError,
    BadRequestError,
    InternalServerError,
    RateLimitError,
)
from pydantic import ValidationError

from buscar import buscar, carregar_recursos
from indexar import ARQUIVO_TRECHOS, MODELO_EMBEDDING
from responder import MODELO_LLM, criar_cliente, responder

load_dotenv()

VERSAO = "v1"
MODO = "baseline"
SPLIT = "dev"
TOP_K = 5
INCLUIR_CONTRAEXEMPLOS = False
LIMITE_POR_TIPO = None

CAMINHO_GABARITO = Path(__file__).parent / "avaliacao" / "gabarito.csv"
PASTA_RESULTADOS = Path(__file__).parent / "resultados"


def calcular_cobertura_fatos(resposta: str, fatos_obrigatorios: str) -> float | None:
    """
    Retorna a fração (0.0 a 1.0) dos fatos obrigatórios encontrados no texto.
    """
    if not fatos_obrigatorios:
        return None

    resposta_min = resposta.lower()
    grupos = fatos_obrigatorios.split("|")
    acertos = 0

    for grupo in grupos:
        sinonimos = grupo.lower().split("/")
        for termo in sinonimos:
            if termo in resposta_min:
                acertos += 1
                break

    return acertos / len(grupos)


def calcular_metricas_linha(
    tipo: str,
    fonte_essencial: str,
    fonte_aceitavel: str,
    fatos_obrigatorios: str,
    resposta_gerada: str,
    ids_recuperados: list[str],
    consta_gerado: bool | None,
    fontes_citadas: list[str],
    modo: str,
) -> dict:
    """Calcula cobertura de fatos, Hit@1, Hit@K, MRR, citação, validade de fontes e aterramento."""
    cobertura_fatos = calcular_cobertura_fatos(resposta_gerada, fatos_obrigatorios)

    if modo == "baseline":
        return {
            "hit_1": None,
            "hit_k": None,
            "mrr": None,
            "hit_citacao": None,
            "fontes_validas": None,
            "acerto_consta": None,
            "cobertura_fatos": cobertura_fatos,
        }

    consta_esperado = tipo != "fora_do_manual"
    acerto_consta = consta_gerado == consta_esperado

    fontes_validas = set(fontes_citadas) <= set(ids_recuperados) and (
        bool(consta_gerado) or len(fontes_citadas) == 0
    )

    if tipo == "fora_do_manual":
        return {
            "hit_1": None,
            "hit_k": None,
            "mrr": None,
            "hit_citacao": len(fontes_citadas) == 0,
            "fontes_validas": fontes_validas,
            "acerto_consta": acerto_consta,
            "cobertura_fatos": cobertura_fatos,
        }

    essenciais = set(fonte_essencial.split("|"))
    aceitaveis = set(fonte_aceitavel.split("|")) if fonte_aceitavel else set()
    todas_validas = essenciais | aceitaveis

    mrr = 0.0

    for posicao, codigo in enumerate(ids_recuperados, start=1):
        if codigo in essenciais:
            mrr = 1.0 / posicao
            break

    hit_1 = mrr == 1.0
    hit_k = mrr > 0.0
    hit_citacao = bool(todas_validas & set(fontes_citadas))

    return {
        "hit_1": hit_1,
        "hit_k": hit_k,
        "mrr": mrr,
        "hit_citacao": hit_citacao,
        "fontes_validas": fontes_validas,
        "acerto_consta": acerto_consta,
        "cobertura_fatos": cobertura_fatos,
    }


def validar_gabarito_contra_indice(df: pd.DataFrame) -> None:
    """Garante que nenhum ID do gabarito ficou dessincronizado com trechos.json."""
    trechos_indice = json.loads(ARQUIVO_TRECHOS.read_text(encoding="utf-8"))
    ids_validos = {t["id"] for t in trechos_indice}
    for _, linha in df.iterrows():
        for col in ("fonte_essencial", "fonte_aceitavel"):
            for codigo in linha[col].split("|"):
                if codigo and codigo not in ids_validos:
                    raise ValueError(
                        f"ID '{codigo}' ({linha['id']}) não existe em trechos.json! Reindexe ou revise o gabarito."
                    )


def montar_registro_vazio(
    linha: pd.Series, ids_recuperados: list[str], status: str, erro: str
) -> dict:
    """Monta linha padronizada quando ocorre falha técnica ou de formato."""
    return {
        "id": linha["id"],
        "split": linha["split"],
        "tipo": linha["tipo"],
        "pergunta": linha["pergunta"],
        "fonte_essencial": linha["fonte_essencial"],
        "fonte_aceitavel": linha["fonte_aceitavel"],
        "ids_recuperados": "|".join(ids_recuperados),
        "consta_no_manual": None,
        "fontes_citadas": "",
        "fatos_obrigatorios": linha["fatos_obrigatorios"],
        "resposta_esperada": linha["resposta_esperada"],
        "resposta_gerada": "",
        "status_api": status,
        "erro_api": erro,
        "hit_1": None,
        "hit_k": None,
        "mrr": None,
        "hit_citacao": None,
        "fontes_validas": None,
        "acerto_consta": None,
        "cobertura_fatos": None,
    }


def executar_avaliacao() -> None:
    """Executa o gabarito com salvamento incremental, metadados do experimento e métricas calibradas."""
    df = pd.read_csv(CAMINHO_GABARITO, keep_default_na=False)
    validar_gabarito_contra_indice(df)

    if SPLIT != "todos":
        df = df[df["split"] == SPLIT]

    if LIMITE_POR_TIPO is not None:
        df = df.groupby("tipo", sort=False).head(LIMITE_POR_TIPO)

    modulo_prompt = importlib.import_module(f"prompts.{VERSAO}")
    cliente = criar_cliente()

    if MODO == "rag":
        embeddings, trechos, modelo_emb = carregar_recursos()

    PASTA_RESULTADOS.mkdir(parents=True, exist_ok=True)
    sufixo_rag = f"_k{TOP_K}_ce{int(INCLUIR_CONTRAEXEMPLOS)}" if MODO == "rag" else ""
    sufixo_lim = f"_lim{LIMITE_POR_TIPO}" if LIMITE_POR_TIPO is not None else ""
    nome_exp = f"{VERSAO}_{MODO}_{SPLIT}{sufixo_rag}{sufixo_lim}"
    arquivo_csv = PASTA_RESULTADOS / f"{nome_exp}.csv"
    arquivo_meta = PASTA_RESULTADOS / f"{nome_exp}.meta.json"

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

            consta_val = resp.consta_no_manual if MODO == "rag" else None
            fontes_val = resp.fontes if MODO == "rag" else []

            metricas = calcular_metricas_linha(
                linha["tipo"],
                linha["fonte_essencial"],
                linha["fonte_aceitavel"],
                linha["fatos_obrigatorios"],
                resp.resposta,
                ids_recuperados,
                consta_val,
                fontes_val,
                MODO,
            )

            registros.append(
                {
                    "id": linha["id"],
                    "split": linha["split"],
                    "tipo": linha["tipo"],
                    "pergunta": linha["pergunta"],
                    "fonte_essencial": linha["fonte_essencial"],
                    "fonte_aceitavel": linha["fonte_aceitavel"],
                    "ids_recuperados": "|".join(ids_recuperados),
                    "consta_no_manual": consta_val,
                    "fontes_citadas": "|".join(fontes_val),
                    "fatos_obrigatorios": linha["fatos_obrigatorios"],
                    "resposta_esperada": linha["resposta_esperada"],
                    "resposta_gerada": resp.resposta,
                    "status_api": "ok",
                    "erro_api": "",
                    **metricas,
                }
            )
        except (ValidationError, BadRequestError) as erro:
            registros.append(
                montar_registro_vazio(linha, ids_recuperados, "erro_formato", str(erro))
            )
        except (RateLimitError, APIConnectionError, InternalServerError) as erro:
            registros.append(
                montar_registro_vazio(linha, ids_recuperados, "erro_api", str(erro))
            )

        pd.DataFrame(registros).to_csv(arquivo_csv, index=False, encoding="utf-8")

    meta = {
        "experimento": nome_exp,
        "versao_prompt": VERSAO,
        "modo": MODO,
        "split": SPLIT,
        "top_k": TOP_K if MODO == "rag" else None,
        "incluir_contraexemplos": INCLUIR_CONTRAEXEMPLOS if MODO == "rag" else None,
        "limite_por_tipo": LIMITE_POR_TIPO,
        "modelo_llm": MODELO_LLM,
        "modelo_embedding": MODELO_EMBEDDING if MODO == "rag" else None,
    }
    arquivo_meta.write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    df_final = pd.DataFrame(registros)
    df_ok = df_final[df_final["status_api"] == "ok"]
    print(f"=== Resultado ({nome_exp}) ===")
    print(
        f"Total: {len(df_final)} | OK: {len(df_ok)} | Erros: {len(df_final) - len(df_ok)}"
    )
    if len(df_ok) > 0:
        print(f"Cobertura de Fatos:   {df_ok['cobertura_fatos'].dropna().mean():.1%}")
        if MODO == "rag":
            print(f"Acerto consta_manual: {df_ok['acerto_consta'].dropna().mean():.1%}")
            print(f"Hit@1 (essencial):    {df_ok['hit_1'].dropna().mean():.1%}")
            print(f"Hit@{TOP_K} (essencial):    {df_ok['hit_k'].dropna().mean():.1%}")
            print(f"MRR (essencial):      {df_ok['mrr'].dropna().mean():.3f}")
            print(f"Hit Citação:          {df_ok['hit_citacao'].dropna().mean():.1%}")
            print(
                f"Fontes Válidas:       {df_ok['fontes_validas'].dropna().mean():.1%}"
            )
    print(f"Salvo em: {arquivo_csv}")


if __name__ == "__main__":
    executar_avaliacao()
