# Monta o prompt e chama o LLM (modos: baseline e rag)
import time
from typing import Literal

from dotenv import load_dotenv
from groq import APIConnectionError, Groq, InternalServerError, RateLimitError

from prompts.v1 import SYSTEM_PROMPT_BASELINE, SYSTEM_PROMPT_RAG
from schema import RespostaRag


def formatar_contexto(trechos_recuperados: list[dict]) -> str:
    """
    Transforma a lista de trechos recuperados em um único texto legível para o LLM"
    """
    blocos = []
    for trecho in trechos_recuperados:
        aviso = " [CONTRAEXEMPLO - O QUE NÃO FAZER]" if trecho["contraexemplo"] else ""
        bloco = f"[ID: {trecho['id']}]{aviso}\n{trecho['texto']}"
        blocos.append(bloco)
    return "\n\n --- \n\n".join(blocos)


load_dotenv()
MODELO_LLM = "openai/gpt-oss-120b"
MAX_TENTATIVAS = 3


def responder(
    pergunta: str,
    cliente: Groq,
    modo: Literal["baseline", "rag"] = "rag",
    trechos_recuperados: list[dict] | None = None,
    system_prompt_rag: str = SYSTEM_PROMPT_RAG,
    system_prompt_baseline: str = SYSTEM_PROMPT_BASELINE,
) -> RespostaRag:
    """
    Monta as mensagens conforme o modo baseline ou rag, chama o LLM da Groq com saída estruturada e retorna o objeto RespostaRag validado.
    """

    if modo == "rag":
        if not trechos_recuperados:
            raise ValueError("No modo 'rag', 'trechos_recuperados' não pode ser vazio")
        contexto = formatar_contexto(trechos_recuperados)
        system_prompt = system_prompt_rag
        conteudo_usuario = f"Contexto:\n\n{contexto}\n\nPergunta:\n{pergunta}"

    elif modo == "baseline":
        system_prompt = system_prompt_baseline
        conteudo_usuario = f"Pergunta:\n{pergunta}"

    else:
        raise ValueError(f"Modo inválido: {modo}")

    for tentativa in range(1, MAX_TENTATIVAS + 1):
        try:
            resposta_api = cliente.chat.completions.create(
                model=MODELO_LLM,
                temperature=0,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": conteudo_usuario},
                ],
                response_format={
                    "type": "json_schema",
                    "json_schema": {
                        "name": "resposta_rag",
                        "strict": True,
                        "schema": RespostaRag.model_json_schema(),
                    },
                },
            )
            break
        except (RateLimitError, APIConnectionError, InternalServerError):
            if tentativa == MAX_TENTATIVAS:
                raise
                time.sleep(2**tentativa)

    texto_json = resposta_api.choices[0].message.content

    return RespostaRag.model_validate_json(texto_json)


if __name__ == "__main__":
    from buscar import buscar, carregar_recursos

    cliente_groq = Groq()
    embeddings, trechos, modelo_emb = carregar_recursos()

    # Pergunta cirúrgica para ver a diferença brutal entre baseline (chute) e rag (manual real)!
    pergunta_teste = "Posso oferecer 8% de desconto logo na abertura para fechar uma cirurgia orçada?"

    print("=== MODO BASELINE (sem manual) ===")
    resp_base = responder(pergunta_teste, cliente_groq, modo="baseline")
    print(resp_base.model_dump_json(indent=2))

    print("\n=== MODO RAG (com trechos recuperados) ===")
    recuperados = buscar(pergunta_teste, embeddings, trechos, modelo_emb, k=5)
    resp_rag = responder(
        pergunta_teste, cliente_groq, modo="rag", trechos_recuperados=recuperados
    )
    print(resp_rag.model_dump_json(indent=2))
