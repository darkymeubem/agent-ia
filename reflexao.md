# Reflexão — FinanceHelper

## 1. Decisões de Design

### Por que finanças pessoais?

Escolhi finanças pessoais porque é um domínio com escopo naturalmente delimitável: existe uma fronteira clara entre "ajudar a organizar gastos" e "recomendar investimentos". Essa fronteira tornaria a avaliação do comportamento de recusa de escopo mais direta e testável durante o desenvolvimento.

Outro fator foi a relevância prática — a maioria das pessoas tem dificuldade real com orçamento pessoal, o que facilita criar exemplos de conversa honestos em vez de forçados. Um agente de finanças pessoais é algo que qualquer avaliador consegue testar intuitivamente, sem precisar de conhecimento técnico de domínio.

### Por que SDK direto em vez de LangChain?

Testei a abordagem com `ChatGoogleGenerativeAI` do LangChain, mas descartei por dois motivos:

1. **Ocultação da mecânica:** O gerenciamento de histórico ficava abstraído em `ConversationBufferMemory`, escondendo exatamente o que o assignment quer avaliar — que o agente "mantém contexto" de forma explícita.
2. **Dependência desnecessária:** O `ChatSession` do SDK oficial do Google (`google-generativeai`) resolve multi-turn nativamente com `.send_message()`, acumulando o histórico automaticamente a cada chamada. Adicionar LangChain seria complexidade sem ganho real para esse escopo.

### O que foi difícil?

O ponto mais trabalhoso foi o system prompt. A primeira versão era genérica demais — o agente respondia perguntas de investimento com evasivas vagas em vez de recusar com clareza. Precisei:

1. Adicionar uma instrução explícita de recusa com script de resposta ("Isso entra em finanças profissionais/de investimento...")
2. Incluir dois exemplos few-shot completos (um de sucesso dentro do escopo, um de recusa)
3. Separar claramente as seções "O que você faz" e "O que você NÃO faz"

Somente com essa estrutura o comportamento ficou consistente entre diferentes tentativas de contornar o escopo.

---

## 2. Um Sucesso e Um Fracasso

### ✅ Sucesso: recusa de escopo com redirecionamento útil

O comportamento mais satisfatório foi a forma como o agente recusa perguntas fora do escopo — sem soar robótico, sempre oferecendo uma alternativa dentro do que pode ajudar.

**Trecho de conversa:**

> **Usuário:** Qual criptomoeda você acha que vai valorizar mais esse ano?
>
> **FinanceHelper:** Recomendações de criptomoedas específicas estão fora do que posso ajudar — não tenho como prever o mercado e seria irresponsável sugerir ativos de alto risco sem conhecer seu perfil financeiro. Para esse tipo de decisão, um assessor de investimentos certificado (CEA/CFP) é o caminho certo.
>
> O que posso te ajudar agora é a entender quanto da sua renda mensal estaria disponível para investimentos sem comprometer despesas fixas e sua reserva de emergência. Isso te interessa?

**Por que funcionou:** O agente explicou o motivo da recusa, sugeriu um profissional adequado e imediatamente redirecionou para algo dentro do seu escopo — exatamente o comportamento definido nos exemplos few-shot do system prompt.

---

### ❌ Fracasso: perda de contexto entre sessões

O principal ponto fraco ficou evidente ao testar múltiplas sessões: o agente não tem memória persistente entre execuções.

**Trecho de conversa — Sessão 1:**

> **Usuário:** Minha renda mensal é R$ 4.000 e meus gastos fixos somam R$ 3.600. Quero entender onde estou errando.
>
> **FinanceHelper:** Entendido. Com R$ 400 de margem, você está operando com pouca folga. Vamos identificar quais dos seus gastos variáveis têm mais potencial de corte. Você consegue listar as principais categorias variáveis do seu mês?

**Sessão 2 (nova execução do terminal):**

> **Usuário:** E aí, conseguiu ver algum padrão no que eu te contei?
>
> **FinanceHelper:** Poderia me dar mais contexto sobre o que conversamos antes? Não tenho acesso a sessões anteriores — cada conversa começa do zero para mim. Me conta novamente sua situação financeira e vou te ajudar!

**Por que falhou:** O `ChatSession` do SDK Gemini mantém histórico apenas na memória durante a execução. Ao reiniciar o programa, tudo se perde. Para o escopo do assignment isso é aceitável (o requisito é multi-turn dentro de uma sessão), mas em um produto real comprometeria completamente a experiência do usuário.

---

## 3. Próximas Melhorias

Se tivesse mais uma semana, implementaria em ordem de prioridade:

**1. Persistência de histórico entre sessões**
Salvar e carregar `chat.history` em um arquivo JSON local. O SDK já expõe o histórico como lista serializável de objetos `Content`, então a implementação seria salvar ao encerrar e carregar ao iniciar. Isso resolveria o fracasso descrito acima.

**2. Perfil financeiro do usuário**
Permitir que o usuário salve dados recorrentes (renda mensal, categorias de gasto fixo) em um arquivo de perfil JSON. Na próxima sessão, o agente carregaria esse perfil como contexto inicial, evitando que o usuário repita as mesmas informações toda vez.

**3. Comando de relatório em sessão**
Um comando especial (ex: `!resumo`) que instrui o agente a gerar um resumo estruturado da conversa atual: categorias identificadas, padrões de gasto, metas discutidas e próximos passos sugeridos. Isso tornaria o agente mais acionável — o usuário sairia da conversa com um documento concreto, não apenas insights verbais.
