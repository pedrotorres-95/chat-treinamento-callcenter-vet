# Formato da resposta: consta_no_manual, resposta, fontes


from pydantic import BaseModel, ConfigDict, Field


class RespostaRag(BaseModel):
    """
    Contrato estruturado para respostas do chatbot com base nos manuais de atendimento.
    """

    model_config = ConfigDict(extra="forbid")

    consta_no_manual: bool = Field(
        description="True apenas se os trechos do manual fornecidos responderem explicitamente à pergunta, e False se os trechos não cobrirem o assunto ou não houver trechos suficientes"
    )
    fontes: list[str] = Field(
        description="Apenas fontes com o formato dos IDs dos trechos (Exemplo: 'parteX#000') e não o nome do arquivo ou título, apenas os IDs efetivamente utilizados na resposta e devolver lista vazia sempre que consta_no_manual for False."
    )
    resposta: str = Field(
        description="Se consta_no_manual for True, a resposta deve ser clara, prática e fiel aos trechos do manual para orientar o atendente (sem inventar regras e sem recomendar condutas de contraexemplo). Se consta_no_manual for False, informar de forma direta que o assunto não consta no manual, sem chutar"
    )


class RespostaBaseline(BaseModel):
    """
    Contrato estruturado para respostas do modo baseline.
    """

    model_config = ConfigDict(extra="forbid")

    resposta: str = Field(
        description="Dê uma orientação prática e objetiva para o atendente (sem mencionar a palavra 'manual')."
    )
