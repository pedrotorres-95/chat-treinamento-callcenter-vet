# Gera os embeddings dos trechos e salva em indice/
import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer

from dividir import PASTA_MARKDOWN, carregar_trechos

MODELO_EMBEDDING = "intfloat/multilingual-e5-small"
PASTA_INDICE = Path(__file__).parent / "indice"
ARQUIVO_EMBEDDINGS = PASTA_INDICE / "embeddings.npy"
ARQUIVO_TRECHOS = PASTA_INDICE / "trechos.json"


def gerar_indice() -> None:
    """
    Carrega os trechos do manual, gera os embeddings e salva o índice local.
    """
    trechos = carregar_trechos(PASTA_MARKDOWN)

    textos_para_embedar = []
    for trecho in trechos:
        textos_para_embedar.append(f"passage: {trecho['texto']}")

    modelo = SentenceTransformer(MODELO_EMBEDDING)
    embeddings = modelo.encode(textos_para_embedar, normalize_embeddings=True)

    PASTA_INDICE.mkdir(parents=True, exist_ok=True)

    np.save(ARQUIVO_EMBEDDINGS, embeddings)

    trechos_json = json.dumps(trechos, ensure_ascii=False, indent=2)

    ARQUIVO_TRECHOS.write_text(trechos_json, encoding="utf-8")

    print(len(trechos), embeddings.shape)


if __name__ == "__main__":
    gerar_indice()
