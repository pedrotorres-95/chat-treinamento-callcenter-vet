# Alterações feitas na conversão do manual (DOCX → Markdown)

A base usada pelo projeto é `data/markdown/parte1..5.md`. Ela foi convertida a partir de um manual interno em DOCX, e a conversão foi feita fora deste repositório. Os arquivos originais não fazem parte do projeto.

## 1. Estrutura

- **Títulos com o caminho completo.** Títulos que se repetem em várias fichas ("A. Como identificar") passaram a levar o contexto: `Ficha 2 (Exames) — A. Como identificar`. Vale também para a Árvore de decisão, o Guia rápido e os Casos da Parte 5.
- **Títulos que eram parágrafos comuns viraram títulos:** "FICHA N", as objeções da Parte 3 (`Quando o tutor diz: “Está muito caro” (categoria: preço)`), as situações difíceis da Parte 4 e as conversas da Parte 5.
- **Seções internas renomeadas.** "PARTE 1/2/3" dentro do documento Parte 1 viraram "Seção 1/2/3", para não confundir com os arquivos Parte 1 a 5. As referências "regras da Parte 2" e "a Regra 1" foram reescritas para apontar a seção certa.
- **Tabelas:** caixas de destaque 1x1 viraram citações (`>`). Tabelas de rótulo e valor ("O que costuma significar", "Como agir") viraram listas. As demais viraram tabelas Markdown.
- **Mensagens de exemplo** receberam o rótulo `Exemplo de mensagem ao tutor`.
- **Contraexemplos marcados.** Nas conversas ruins da Parte 5, o título leva "CONTRAEXEMPLO", há um aviso no início do bloco e cada fala da atendente aparece como "Atendente (exemplo errado)".

## 2. Estatísticas internas removidas

Substituídas por formulações qualitativas, mantendo o sentido da orientação:

| Onde | Antes | Depois |
|---|---|---|
| Ficha 1 | 41 orçamentos/mês, mediana de R$ 2.000 | removido |
| Ficha 1 | 60% das vendas com cirurgia pagas com 2+ meios (8% nas demais); "seis em cada dez famílias" | "a maior parte montou o pagamento sozinha, juntando dois ou mais meios" |
| Ficha 1 | 43% das cirurgias em até 7 dias | "a maior parte é agendada na primeira semana" |
| Ficha 1 | "60% precisam e quase nenhum pede" | "a maioria precisa e quase ninguém pede" |
| Ficha 2 | 84 orçamentos/mês, ticket mediano de R$ 416 | removido |
| Ficha 2 | 44% dos atendimentos de especialista vêm de encaminhamento | "boa parte" |
| Ficha 4 | cerca de 21 orçamentos/mês | removido |
| Ficha 5 | "quatro em cada dez nunca voltam"; R$ 263 contra R$ 1.940; 1.368 tutores; 40% dos casos | formulações qualitativas |
| Ficha 5 | tabela das trilhas com % de retorno e mediana de dias até a 2ª visita | colunas removidas; ficou "Quando você contata" |
| Parte 5 | conversão pesa 10% na avaliação, os outros 90%… | "pesa pouco; a maior parte mede o que você controla" |

## 3. Valores operacionais trocados por fictícios

São regras que o chatbot precisa saber responder, então ficaram com valores plausíveis:

| Item | Original | Fictício |
|---|---|---|
| Consulta com especialista e ultrassom abdominal | R$ 135 | R$ 150 |
| Avaliação cardiológica | R$ 275 | R$ 310 |
| Desconto dentro da autonomia | 5% a 10% | 5% a 8% |
| Parcelamento em internação de valor alto | 13x a 21x | 12x a 18x |
| Limite da régua de follow-up | R$ 500 | R$ 600 |
| Orçamento de exemplo (Parte 4) | 900 + 560 + 170 + 112 = R$ 1.742 | 950 + 590 + 180 + 130 = R$ 1.850 |

**Mantidos:** prazos de resultado de exames (são referências laboratoriais gerais), dias de atendimento dos especialistas (informação que já é passada ao tutor) e os valores das conversas de exemplo (R$ 1.500, R$ 1.400 etc.), que são cenários ilustrativos.

## 4. Lacunas preenchidas com a resposta mais provável

| Onde | Antes | Depois |
|---|---|---|
| Parte 4 — Quando escalar: reclamação de atendimento | [DECISÃO DA GESTÃO NECESSÁRIA] | Coordenação de atendimento |
| Parte 4 — Quando escalar: tutor exaltado ou agressivo | [DECISÃO DA GESTÃO NECESSÁRIA] | Coordenação de atendimento |
| Parte 4 — Situação difícil: reclamação de atendimento | [DECISÃO DA GESTÃO NECESSÁRIA] | Encaminhe à coordenação de atendimento |
| Parte 5 — Guia rápido: quem acionar | [definir] | Coordenação de atendimento |

Como o manual não tem mais lacunas, os casos de teste do tipo "o manual não cobre isso" precisam vir de perguntas sobre assuntos ausentes do manual (horário de funcionamento, estacionamento etc.).

## 5. Mantido de propósito

- **Placeholders das mensagens** ([nome], [pet], Dr. [cirurgião]): são lacunas para o atendente preencher.
- **Conteúdo repetido entre as partes** (objeções, ordem das alavancas, SEMPRE e NUNCA): todo manual real é redundante, e isso é um desafio de busca a medir, não a esconder.
