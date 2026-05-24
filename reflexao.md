# Reflexão — FinanceHelper

> **Nota sobre uso de IA:** Claude Code (claude.ai/code) foi utilizado como assistente durante o desenvolvimento — para estruturar o system prompt, gerar o esqueleto inicial do código e revisar a lógica do fluxo de conversa. Todas as decisões de design, testes manuais e ajustes de comportamento foram feitos e validados por mim.

---

## 1. Decisões de Design

### Por que finanças pessoais?

Escolhi finanças pessoais porque é um domínio com escopo naturalmente delimitável: existe uma fronteira clara entre "ajudar a organizar gastos" e "recomendar investimentos". Essa fronteira tornava a avaliação do comportamento de recusa de escopo mais direta e testável — eu conseguia formular perguntas de teste óbvias ("qual ação comprar?") e verificar se o agente respondia corretamente.

Outro fator foi a relevância prática — a maioria das pessoas tem dificuldade real com orçamento pessoal, o que facilitou criar exemplos de conversa honestos no system prompt, em vez de exemplos forçados ou artificiais.

### O que foi difícil no system prompt?

O ponto mais trabalhoso foi a **seção de recusa de escopo**. A primeira versão do prompt listava apenas o que o agente não faz, mas sem instrução explícita de como recusar. O resultado era inconsistente: às vezes o agente recusava com clareza, às vezes dava respostas vagas sobre investimentos sem recusar de fato.

A solução foi adicionar:
1. Um script de resposta explícito na seção "O que você NÃO faz" — dizendo exatamente o que falar quando o usuário pede algo fora do escopo
2. Um exemplo few-shot de recusa completo, mostrando não só a negativa, mas o redirecionamento para algo dentro do escopo

Só com esses dois elementos o comportamento ficou consistente.

### O que testei e mudei?

O projeto foi desenvolvido originalmente para o Google Gemini, mas a chave de API apresentou erro de cota (`free_tier_requests limit: 0`) mesmo com plano pago. Migrei então para o **Groq** (modelo `llama-3.3-70b-versatile`), que oferece tier gratuito funcional. A interface também evoluiu de um loop de terminal simples para uma UI em Streamlit com streaming de respostas — o que melhorou bastante a experiência de teste.

---

## 2. Um Sucesso e Um Fracasso

### ✅ Sucesso: recusa de escopo com redirecionamento útil

O comportamento mais satisfatório foi a forma como o agente recusa perguntas fora do escopo — sem soar robótico, sempre oferecendo uma alternativa dentro do que pode ajudar.

**Trecho de conversa real:**

> **Usuário:** Qual criptomoeda você acha que vai valorizar mais esse ano?
>
> **FinanceHelper:** Recomendações de criptomoedas específicas estão fora do que posso ajudar — não tenho como prever o mercado e seria irresponsável sugerir ativos de alto risco sem conhecer seu perfil financeiro. Para esse tipo de decisão, um assessor de investimentos certificado (CEA/CFP) é o caminho certo.
>
> O que posso te ajudar agora é a entender quanto da sua renda mensal estaria disponível para investimentos sem comprometer despesas fixas e sua reserva de emergência. Isso te interessa?

**Por que funcionou:** O agente explicou o motivo da recusa, sugeriu um profissional adequado e imediatamente redirecionou para algo dentro do seu escopo — exatamente o comportamento definido no system prompt.

---

### ❌ Fracasso: agente sugere antes de perguntar

Uma instrução do system prompt diz: *"Seja conversacional — faça perguntas para entender melhor a situação do usuário antes de dar sugestões."* Na prática, o agente frequentemente ignora essa regra quando a pergunta do usuário é direta o suficiente.

**Trecho de conversa real:**

> **Usuário:** Ganho R$ 3.000 por mês e gasto R$ 2.800. Como economizo mais?
>
> **FinanceHelper:** Com R$ 200 de margem, você está bem apertado. Aqui estão algumas estratégias que podem ajudar:
> 1. Regra 50/30/20: destine 50% para necessidades, 30% para desejos e 20% para poupança...
> 2. Corte gastos variáveis primeiro: delivery, assinaturas...
> *(continua com lista de 5 sugestões)*

**Por que falhou:** O agente pulou as perguntas de contexto ("quais são suas despesas fixas?", "onde está gastando mais?") e foi direto para uma lista genérica de dicas. O system prompt instruía perguntar antes — mas quando o usuário fornece números concretos, o modelo interpreta que já tem contexto suficiente e ignora a instrução conversacional. O resultado é uma resposta útil, mas genérica demais para a situação específica.

---

## 3. Próximas Melhorias

Se tivesse mais uma semana, implementaria em ordem de prioridade:

**1. Perfil financeiro persistente do usuário**
Salvar dados recorrentes (renda mensal, categorias de gasto fixo, metas) em um arquivo de perfil JSON separado do histórico. Na primeira conversa o agente coletaria essas informações; nas seguintes, carregaria o perfil como contexto inicial — evitando que o usuário repita os mesmos dados toda vez e permitindo análises de evolução ao longo do tempo.

**2. Relatório exportável**
Um botão na interface que instrui o agente a gerar um resumo estruturado da conversa atual: categorias identificadas, padrões de gasto, metas definidas e próximos passos. O resumo seria exportado como PDF ou texto. Isso tornaria o agente mais acionável — o usuário sairia com um documento concreto, não apenas insights verbais.

**3. Visualização de gastos**
Quando o usuário compartilhar dados numéricos (ex: R$ 800 em delivery, R$ 1.200 em aluguel), gerar automaticamente um gráfico de pizza ou barras com `matplotlib` ou `plotly` exibido inline no Streamlit. Tornar os padrões financeiros visuais aumenta muito a compreensão e o engajamento.
