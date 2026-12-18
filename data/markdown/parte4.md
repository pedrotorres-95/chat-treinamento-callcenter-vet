# Manual de Atendimento — Parte 4 de 5: CRM, WhatsApp, escalonamento e situações difíceis

*Clínica Veterinária · Call Center WhatsApp*

> Nem todo atendimento precisa terminar em venda.
>
> Mas todo atendimento precisa terminar registrado.

## CRM — o que fazer, passo a passo

> **A regra que organiza tudo**
>
> Uma linha por OPORTUNIDADE, não por cliente.
>
> O mesmo tutor pode ter três linhas abertas ao mesmo tempo: exame do pet A, cirurgia do pet B, especialista do pet A.

### As cores das colunas

| Cor | Significa | Você edita? |
|---|---|---|
| Laranja — CÓD. ANIMAL | A chave de tudo. Vem do script ou você digita. | Só em entrada manual |
| Azul escuro | Vem do script de importação | Não |
| Vermelho — ALERTA | Verificação automática | Não. Mas leia SEMPRE |
| Cinza | Busca automática pelo código do animal | Só se o animal não for encontrado |
| Amarelo | É o que você preenche | Sim |
| Cinza escuro | Calculado pela planilha | Não |

### 1. Ao pegar o caso

| Confira | Se... |
|---|---|
| A coluna ALERTA | Disser ÓBITO: encerre, não há contato. Qualquer outro alerta: leia antes de falar. |
| O cenário e o valor | Definem a régua de cadência e o tipo de conversa. |
| Os itens do orçamento | Você precisa saber do que está falando sem perguntar ao tutor. |
| A origem | Se for Externo, o tutor é cliente de outro veterinário. Não ofereça consulta. |
| Há quantos dias foi | Muda o tom. 3 dias é recente; 25 dias está quase encerrando. |

Depois disso, escreva seu nome na coluna Atendente. A partir daí o caso é seu.

### 2. Durante o atendimento

| Sempre que... | Registre |
|---|---|
| Você fizer um contato | Some 1 em Nº toques e marque a data em Data últ. toque (Ctrl + ;) |
| Ele responder | Atualize o Status. Nunca deixe em branco. |
| Você oferecer algo | Registre em Alavanca: composição, parcelamento, escalonamento, priorização ou desconto |
| Ele disser algo relevante | Anote em Observações. Ex.: só pode terças, decide com a filha, tem medo de anestesia |
| Você encaminhar ao veterinário | Status = Em avaliação clínica |

### 3. Ao encerrar

| Desfecho | Status | Mais o quê |
|---|---|---|
| Agendou | Agendado | Programe a confirmação de véspera |
| Fez o procedimento | Convertido | Preencha o Valor fechado |
| Recusou de forma clara | Perdido | Motivo de perda — obrigatório |
| Régua esgotada, sem recusa | Dormindo | Não é perda. Não preencha motivo. |
| Animal faleceu | Perdido | Motivo 8. Avise para bloquear a ficha. |

> **A distinção que mais importa no motivo de perda**
>
> Motivo 1 — Financeiro, sem condição no momento: resolve com prazo, parcelamento ou escalonamento.
>
> Motivo 2 — Financeiro, achou caro: resolve com percepção de valor.
>
> Parecem iguais e não são. Se forem misturados, a clínica passa a dar desconto para quem precisava só de prazo — perdendo margem sem ganhar conversão.

### 4. Campos que nunca podem ficar vazios

> Atendente — quem está com o caso.
>
> Status — em qualquer situação, sempre.
>
> Nº toques e Data últ. toque — depois de cada contato.
>
> Motivo de perda — sempre que o status for Perdido.
>
> Valor fechado — sempre que o status for Convertido.
>
> Cód. animal — em entrada manual, é o que faz tudo funcionar.

Um registro sem motivo de perda não vale nada. É a diferença entre saber por que a clínica perde e apenas saber que perdeu.

### 5. Quando você cria a linha (segunda visita ou WhatsApp)

| Campo | O que colocar |
|---|---|
| Unidade | A sua |
| Data | A data do evento — a visita, ou o dia que ele te procurou |
| Cód. animal | O número no sistema. Pet, tutor e telefone aparecem sozinhos. |
| Cenário / Trilha | 2V-A a 2V-E para segunda visita; C1 a C6 se ele procurou por outro motivo |
| Atendente | Seu nome |

> **Se o código não for encontrado**
>
> É cliente cadastrado depois da última atualização da base. O alerta avisa.
>
> Digite nome do pet, tutor e telefone POR CIMA das colunas cinza — apaga a fórmula só daquela linha.
>
> Na próxima atualização da base, volta ao normal.

## WhatsApp Business

> **[CONFIRMAR COM A GESTÃO]**
>
> As recomendações abaixo pressupõem o aplicativo WhatsApp Business com etiquetas e respostas rápidas.
>
> Se a equipe usa uma plataforma diferente (API, multiatendimento), algumas funções podem não existir ou ter outro nome.
>
> Antes de treinar a equipe, confirme quais recursos estão disponíveis e se já existem etiquetas e respostas rápidas configuradas — não vale criar do zero o que já existe.

### Organização das conversas

A conversa no WhatsApp e a linha no CRM precisam contar a mesma história. Se as duas divergirem, a informação some.

| Prática | Por quê |
|---|---|
| Etiquete a conversa pelo status do CRM | Você enxerga a fila sem abrir a planilha |
| Fixe as conversas que precisam de ação hoje | Elas somem no meio das novas se não forem fixadas |
| Arquive o que estiver encerrado | Conversa encerrada ocupando espaço faz você perder as ativas |
| Nunca apague conversa | O histórico é a única memória do que foi combinado |

> **Sugestão de etiquetas**
>
> Aguardando resposta · Em negociação · Aguardando decisão · Com o veterinário · Agendado · Encerrado
>
> Se já existirem etiquetas em uso, mantenha as que existem — o importante é que todas usem as mesmas.

### Respostas rápidas

Servem para informação que não muda: preparo de exame, endereço, horários, o que levar. Não servem para conduzir conversa.

> **Bons usos de resposta rápida**
>
> Preparo do ultrassom (jejum de 8 horas, bexiga cheia).
>
> Endereço e como chegar.
>
> Horários de funcionamento e dias de cada especialista.
>
> Orientação de jejum pré-cirúrgico.
>
> O que levar no dia da consulta com especialista.

> **Nunca use resposta rápida para**
>
> A primeira mensagem de um contato. Ela precisa ter o nome do animal.
>
> Responder objeção. Objeção exige entender o caso.
>
> Follow-up. Se as cinco mensagens forem iguais para todo mundo, o tutor percebe e bloqueia.

### Como escrever

| Faça | Evite |
|---|---|
| Blocos curtos, uma ideia por mensagem | Um parágrafo enorme com tudo junto |
| Nome do animal sempre que possível | "seu pet", "o animalzinho" |
| Linguagem simples e natural | Termos técnicos que ele não vai entender |
| Uma pergunta por vez | Três perguntas na mesma mensagem |
| Emoji com moderação, se combinar com a conversa | Sequência de emojis, ou emoji em assunto delicado |
| Responder no mesmo tom que ele usa | Formalidade excessiva ou informalidade forçada |

### Áudio: quando sim e quando não

| Use áudio quando | NÃO use áudio quando |
|---|---|
| A explicação for longa e você quer soar humana | For a primeira mensagem de um contato novo |
| O tutor mandar áudio primeiro | Envolver valor, prazo ou qualquer coisa que ele precise reler |
| O assunto for delicado e a voz ajudar a acolher | For orientação de preparo — precisa ficar por escrito |
| For um recado curto de acompanhamento | Você não souber se ele pode ouvir naquele momento |

> **A regra do áudio**
>
> Tudo que o tutor vai precisar consultar depois — valor, data, jejum, endereço — vai por escrito. Sempre.
>
> Áudio serve para acolher, não para informar.
>
> E áudio longo cansa. Se passar de um minuto, provavelmente deveria ser texto.

### Enviar orçamento pelo WhatsApp

| Faça | Por quê |
|---|---|
| Mande o valor no corpo da mensagem, não só em anexo | Nem todo mundo abre PDF no celular |
| Explique o que está incluído | Um número solto vira comparação de preço |
| Diga as formas de pagamento na mesma mensagem | Antecipa a objeção antes de ela existir |
| Termine com uma pergunta, não com o valor | Valor no final da mensagem encerra a conversa |

> **Exemplo de mensagem ao tutor:**
>
> Dona [nome], segue o que o Dr. [nome] indicou para a [pet]:
>
> · Cirurgia 4A — R$ 950
>
> · Anestesia — R$ 590
>
> · Material — R$ 180
>
> · Exames pré-operatórios — R$ 130
>
> Total: R$ 1.850
>
> Dá para dividir entre pix e cartão, e o cartão pode ser parcelado. Quer que eu monte as opções que caibam melhor para a senhora?

### Depois de enviar o orçamento

Não espere ele responder para saber o que fazer. A régua começa a contar a partir do envio: primeiro toque em 24 a 48 horas, e ele NÃO menciona o valor de novo.

## Quando parar e quando escalar

### Quando parar de vender

> **Pare imediatamente quando**
>
> Ele disser não de forma clara. Uma vez basta — não existe "insistir de leve".
>
> Ele pedir para não receber mais mensagens.
>
> O animal tiver falecido.
>
> Ele disser que já fez o procedimento em outro lugar.
>
> A régua de cadência estiver esgotada.
>
> A conversa envolver luto, eutanásia ou perda recente.

> **E entenda por quê**
>
> Um tutor que não teve condições, mas foi tratado com respeito, indica a clínica para outras pessoas.
>
> Um tutor pressionado não volta — e conta a experiência para todo mundo.
>
> Encerrar bem é parte do trabalho. Não é fracasso.

### Quando escalar — e para quem

| Situação | Quem acionar | O que informar |
|---|---|---|
| Qualquer pergunta clínica: risco, gravidade, prognóstico, necessidade | Veterinário de plantão na internação | Nome do animal, o que o tutor perguntou e quem indicou |
| Dúvida sobre a cirurgia específica daquele animal | Cirurgião responsável pelo caso | Nome do animal, o orçamento e a dúvida exata |
| Tutor quer segunda opinião sobre indicação de fora | Cirurgião ou especialista | Que é segunda opinião, e o que o veterinário externo indicou |
| Pedido financeiro além da sua autonomia | Administrativo | Valor orçado, o que você já ofereceu, quanto o tutor consegue |
| Reclamação sobre atendimento recebido | Coordenação de atendimento | Nome do tutor e do animal, o que aconteceu, quando e com quem, nas palavras do tutor |
| Tutor exaltado ou agressivo | Coordenação de atendimento | Nome do tutor e do animal, o que motivou a irritação e o que já foi dito na conversa |

> **Escalar não é passar o problema adiante**
>
> Quando você aciona alguém, o caso continua sendo seu. Você acompanha até o desfecho.
>
> Se encaminhou ao veterinário, verifique em até 5 dias úteis se a conversa aconteceu.
>
> Se encaminhou ao administrativo, retorne ao tutor com a resposta — mesmo que seja negativa.
>
> O tutor não deve precisar cobrar retorno de ninguém.

### Quando continuar sozinha

> Barreira financeira dentro da sua autonomia — composição, parcelamento, desconto de 5 a 8%.
>
> Barreira de agenda ou logística.
>
> Dúvida sobre preparo, prazo, o que levar, como funciona.
>
> Tutor indeciso que precisa de tempo.
>
> Tutor comparando preço com outra clínica.

## Situações difíceis

Estas conversas saem do fluxo normal. Todas têm em comum a mesma coisa: a resposta certa começa por reconhecer o que a pessoa está sentindo, não por resolver o problema.

### Situação difícil: O tutor está exaltado ou agressivo

- **Como agir:** Não responda no mesmo tom e não se justifique. Baixe o ritmo, reconheça a irritação e traga a conversa para o concreto.
- **O que dizer:** "Entendo que a senhora esteja chateada, e faz sentido. Me conta o que aconteceu que eu vou verificar aqui."
- **O que NÃO dizer:** "Não precisa falar assim comigo" · "não fui eu que fiz isso" · qualquer defesa da clínica antes de ouvir
- **Quando escalar:** Se persistir a agressividade, ou se houver ofensa pessoal, encerre com educação e escale.

### Situação difícil: O tutor está muito ansioso

- **Como agir:** Reduza o volume de informação. Responda uma coisa por vez e confirme se ficou claro antes de seguir.
- **O que dizer:** "Vamos com calma que eu te explico tudo. Primeiro me diz: o [pet] está comendo?"
- **O que NÃO dizer:** Mandar tudo de uma vez · usar termos técnicos · dizer "fica tranquila" sem resolver nada
- **Quando escalar:** Se a ansiedade for sobre o quadro clínico, encaminhe ao veterinário — ela não passa com informação comercial.

### Situação difícil: O tutor está chorando ou muito abalado

- **Como agir:** Pare de conduzir. Fique. Não tente resolver nada nesse momento.
- **O que dizer:** "Imagino o quanto isso está sendo difícil. Fica à vontade, eu estou aqui."
- **O que NÃO dizer:** Emendar no assunto comercial · "vai ficar tudo bem" · qualquer coisa que soe como pressa
- **Quando escalar:** Se houver luto recente ou eutanásia, encerre o assunto comercial completamente e informe a gestão.

### Situação difícil: O tutor está reclamando do preço, com irritação

- **Como agir:** Separe a reclamação da negociação. Ele quer ser ouvido antes de receber uma proposta.
- **O que dizer:** "Entendo, é um valor alto mesmo. Deixa eu te explicar como ele é montado, e depois a gente vê o que dá para fazer."
- **O que NÃO dizer:** "Nossos preços são justos" · comparação com concorrente · desconto imediato para acalmar
- **Quando escalar:** Se ele questionar a integridade da clínica, escale — não tente defender sozinha.

### Situação difícil: O tutor está reclamando do atendimento que recebeu

- **Como agir:** Ouça inteiro sem interromper. Não minimize e não explique o lado da clínica antes de ele terminar.
- **O que dizer:** "Sinto muito que tenha sido assim. Me conta o que aconteceu que eu vou levar isso para quem precisa saber."
- **O que NÃO dizer:** "Deve ter sido um mal-entendido" · "aqui a gente não faz isso" · justificar antes de ouvir
- **Quando escalar:** Sempre. Reclamação de atendimento não se resolve no call center. Encaminhe à coordenação de atendimento.

### Situação difícil: O tutor diz que encontrou preço menor em outro lugar

- **Como agir:** Trate como informação, não como ameaça. Ajude a comparar o que está incluído em cada orçamento.
- **O que dizer:** "Pode ser mesmo, os valores variam. Só vale conferir se lá inclui anestesia, material e o acompanhamento — em muitos lugares vem separado."
- **O que NÃO dizer:** Desqualificar a outra clínica · perguntar quanto é para cobrir · dar desconto na hora
- **Quando escalar:** Não precisa escalar. Se ele optar pelo outro, agradeça e encerre bem.

### Situação difícil: O tutor questiona se a cirurgia é mesmo necessária

- **Como agir:** Não defenda a indicação. Você não examinou o animal. Transmita o que está registrado e ofereça acesso a quem indicou.
- **O que dizer:** "O que está registrado é que o Dr. [nome] observou [motivo]. Se quiser conversar com ele antes de decidir, faz todo sentido — consigo organizar."
- **O que NÃO dizer:** "Se ele indicou é porque precisa" · qualquer afirmação sua sobre a necessidade
- **Quando escalar:** Encaminhe ao veterinário ou cirurgião. Sempre.

### Situação difícil: O tutor questiona a indicação de outro veterinário

- **Como agir:** Não opine sobre o colega, em hipótese alguma. Ofereça a avaliação como caminho, não como julgamento.
- **O que dizer:** "Buscar uma avaliação antes de operar é totalmente normal, e a maioria dos veterinários acha bom. O Dr. [nome] examina o [pet] e te fala o que ele acha."
- **O que NÃO dizer:** Concordar que o outro errou · discordar do outro · qualquer comentário sobre a conduta dele
- **Quando escalar:** Se o cirurgião discordar da indicação externa, a comunicação disso é dele, não sua.

### Situação difícil: O tutor pede informação médica que você não pode dar

- **Como agir:** Não dê. Mesmo sabendo. Mesmo parecendo simples. Mesmo ele insistindo três vezes.
- **O que dizer:** "Essa é uma pergunta importante demais para eu responder — eu não quero te dar uma informação errada. Quem consegue te dizer com segurança é o Dr. [nome]."
- **O que NÃO dizer:** "Normalmente é..." · "na minha experiência..." · "acho que..." · qualquer estimativa de risco
- **Quando escalar:** Veterinário de plantão, ou cirurgião do caso. Combine o retorno e cumpra.

### Situação difícil: O tutor exige desconto como condição

- **Como agir:** Não trate como negociação de mercado. Descubra se é necessidade real ou hábito de barganha.
- **O que dizer:** "Deixa eu te ajudar a organizar isso. Antes de falar em desconto, muita gente resolve dividindo entre pix e cartão. Quer que eu monte as opções?"
- **O que NÃO dizer:** Dar o desconto de imediato · negar secamente · dizer "não posso fazer nada"
- **Quando escalar:** Se ele pedir além dos 5 a 8%, encaminhe ao administrativo com o histórico do caso.

### Situação difícil: O tutor quer cancelar um procedimento agendado

- **Como agir:** Não tente reverter na hora. Descubra o motivo primeiro — a maioria dos cancelamentos é logística ou financeira, não desistência.
- **O que dizer:** "Sem problema, eu cancelo. Só para eu entender e te ajudar: aconteceu alguma coisa, ou foi a data que não deu certo?"
- **O que NÃO dizer:** "Tem certeza?" repetido · fazer ele se sentir culpado · pressionar para remarcar na hora
- **Quando escalar:** Se o cancelamento for por insatisfação com a clínica, escale.

### Situação difícil: O tutor diz que não confia na clínica

- **Como agir:** Não se defenda e não peça para ele confiar. Ofereça o que ele pode verificar sozinho.
- **O que dizer:** "Entendo, e a senhora tem todo direito de questionar. O que eu posso fazer é te colocar para conversar diretamente com o Dr. [nome] — a senhora avalia por si mesma."
- **O que NÃO dizer:** "Somos uma clínica séria" · elogiar a própria equipe · listar qualificações
- **Quando escalar:** Se a desconfiança vier de uma experiência anterior ruim, escale.

> Em todas essas situações, a primeira coisa não é resolver.
>
> É reconhecer o que a pessoa está sentindo.
