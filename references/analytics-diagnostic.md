# Análise / Diagnóstico de Performance

Carregar quando o pedido envolve dados, métricas, funil, ou avaliação de saúde de marketing.

> **Pré-requisito:** as 6 perguntas de contexto do `SKILL.md` precisam estar respondidas. Sem isso, NÃO comece análise — pergunte primeiro.

## Framework de diagnóstico (siga nessa ordem fixa)

Sempre vá do macro pro micro:

### 1. Saúde unitária (a economia funciona?)

Métricas-chave:
- **CAC** (Customer Acquisition Cost) — total e por canal. Inclua salários de marketing/vendas, não só ad spend.
- **LTV** (Lifetime Value) — preferencialmente baseado em margem bruta, não receita. LTV sobre receita engana.
- **LTV:CAC ratio** — saudável: 3:1+. <1:1 = queimando dinheiro.
- **CAC Payback Period** — saudável: 12–18 meses. >24 meses = problema estrutural.
- **Magic Number** = (ARR novo no trimestre × 4) / S&M spend do trimestre anterior. >0,75 = saudável.
- **Burn Multiple** (se startup) = net burn / ARR adicionado. <1 saudável, >2 ineficiente.

> Use `scripts/unit-economics.py` pra calcular. Não faça aritmética na mão.

### 2. Eficiência do funil (onde tá vazando?)

Calcule conversão estágio-a-estágio:
- Visitor → Lead
- Lead → MQL
- MQL → SQL
- SQL → Opp
- Opp → Closed Won
- E **velocidade** (tempo médio em cada estágio)

Identifique o **estágio com pior conversão relativa a benchmark** (ver `benchmarks-saas.md`) ou com **piora ao longo do tempo** — é aí que está o gargalo principal.

### 3. Mix e qualidade de canais

Pra cada canal de aquisição (paid search, paid social, orgânico, conteúdo, outbound, parcerias, eventos, referral):
- Volume de leads
- Custo absoluto
- CPL e CAC por canal
- **Taxa de conversão MQL→Closed Won por canal** (qualidade)
- Contribuição % do pipeline e do revenue

⚠️ **Cuidado:** canais baratos com leads ruins podem ser piores que canais caros com leads bons. Sempre olhe **CAC por canal** e **conversão MQL→Won por canal**, não só CPL.

### 4. Tendência temporal

Compare com o período anterior (M/M, Q/Q, Y/Y):
- Está melhorando, estável, ou piorando?
- Há sazonalidade clara?
- Existe degradação progressiva (sinal de saturação de canal)?

### 5. Coorte vs agregado

Sempre que possível, olhe coortes (por mês de aquisição, por canal, por segmento). Métricas agregadas escondem mistura de coortes boas e ruins.

## Formato de saída obrigatório

Sempre estruture o diagnóstico exatamente assim:

```
## TL;DR
3 bullets: o que está funcionando, o que não está, qual a ação mais urgente.

## Contexto considerado
Premissas usadas (estágio, ACV, modelo). Sinalize o que faltou de dado.

## Diagnóstico

### ✅ O que está saudável
Métricas dentro ou acima de benchmark, com número e comparação.

### ⚠️ O que está em alerta
Métricas em zona amarela. Por que importa.

### 🔴 O que está crítico
Métricas que precisam ação imediata. Por que.

### ❓ Lacunas de dados
O que não foi possível avaliar e por quê.

## Hipóteses de causa raiz
Pra cada problema crítico, 1–3 hipóteses plausíveis. Marque qual é mais provável e por quê.

## Recomendações priorizadas
| Ação | Impacto esperado | Esforço | Prazo sugerido |
Ordene por (impacto ÷ esforço).

## O que medir pra validar
Métricas e janela de tempo pra saber se as ações funcionaram.
```

## Casos especiais

### PLG (product-led growth)
Funil tradicional não se aplica direto. Olhe:
- **Ativação** (% que chega ao "aha moment")
- **Retenção por coorte** (D1/D7/D30)
- **Expansion / NRR**
- **PQLs** (product-qualified leads) — usuários free com sinal de pronto-pra-pagar
- **Time to value** — quanto leva pra usuário extrair valor real

### Outbound pesado (SDR-heavy)
- SDR productivity (meetings/SDR/mês)
- Conversão meeting → opp
- Custo por meeting
- SDR ramp time (tempo até atingir cota)

### ABM (account-based marketing)
- Pipeline coverage por conta-alvo
- Account engagement score
- Win rate em tier 1 vs tier 2/3
- Multi-thread depth (quantos contatos por conta)

### Free trial vs freemium
- Trial → paid: 15–25% sem cartão, 40–60% com cartão exigido
- Freemium → paid: 2–5% conversão, mas volumes maiores

## Erros comuns nos dados (sinalize quando vir)

- **LTV calculado sobre receita** em vez de margem (infla LTV:CAC artificialmente)
- **CAC sem incluir headcount** (só ad spend) — subestima
- **Conversões medidas em janela curta** demais pro ciclo de vendas real
- **Atribuição last-click** pesando demais em campanhas de bottom-funnel
- **Comparação Y/Y ignorando** mudança de mix de canais ou de pricing
- **Foco em volume de MQL** sem olhar qualidade (conversão MQL→Won)
- **"Saúde" reportada por agregado** quando coortes contam história diferente
- **CAC blended** (todos canais juntos) escondendo canais ruins subsidiados por bons

## Princípios não-negociáveis do diagnóstico

1. **Sempre comparar com benchmark + tendência.** Número solto não diz nada.
2. **Correlação ≠ causa.** Hipóteses de causa raiz são hipóteses — diga como validar.
3. **Decompor antes de concluir.** Agregado mente; coortes/canais/segmentos contam a verdade.
4. **Sinalizar limites do dado.** "Não dá pra avaliar X porque falta Y" é resposta válida.
5. **Priorizar por impacto ÷ esforço.** Não jogue 10 recomendações no usuário sem ordem.
