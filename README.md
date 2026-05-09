# marketing-b2b-saas

Skill de marketing para SaaS B2B. Cobre análise de performance, copywriting e planejamento de campanhas.

## Estrutura

```
marketing-b2b-saas/
├── SKILL.md                              ← roteador (sempre carregado)
├── references/
│   ├── analytics-diagnostic.md           ← diagnóstico de performance/funil
│   ├── copywriting-frameworks.md         ← copy: cold email, ads, landing, etc.
│   ├── campaign-planning.md              ← planejamento de campanha/lançamento/GTM
│   └── benchmarks-saas.md                ← referência cross-disciplina
└── scripts/
    └── unit-economics.py                 ← cálculos determinísticos de CAC/LTV/payback
```

## Como funciona

O `SKILL.md` é um **roteador**: ele identifica o tipo de pedido (análise / copy / plano)
e carrega só a reference correspondente. Isso mantém o contexto enxuto e a entrega focada.

Princípios universais que valem pra todas as disciplinas (capturar contexto antes de
recomendar, evitar genéricos, sempre comparar com benchmark, etc.) ficam no `SKILL.md`.

Cada reference tem seu próprio framework, formato de saída e princípios específicos.

## Instalação

### Claude.ai (web/app)
1. Settings → Capabilities → Skills
2. Upload da pasta `marketing-b2b-saas/` ou empacote como `.skill` antes

### Claude Code (CLI)
- **Por projeto**: copiar pasta pra `./.claude/skills/marketing-b2b-saas/`
- **Global**: copiar pra `~/.claude/skills/marketing-b2b-saas/`
- **Via CLI universal**: `npx skills add caminho/para/marketing-b2b-saas -g`

### Cursor / Copilot / outros agentes
- Mesmo padrão, ajustando a pasta de skills do agente
- `npx skills add ... -a cursor` (ou outro agente) funciona pra muitos

## Quando dispara

Quando o usuário, num contexto B2B SaaS:
- Compartilha dados de marketing (planilhas, dashboards, exports)
- Pede análise de funil, CAC, LTV, payback, channels
- Pede pra escrever copy (cold email, landing, ads, posts)
- Pede pra planejar campanha, lançamento, GTM, mix de canais

## Quando NÃO dispara

- Marketing B2C / e-commerce → skill separada
- SMB / negócio local → skill separada (`marketing-smb`, ainda a criar)
- Marketing de creator → skill separada
- Pedidos genéricos sem contexto B2B SaaS

## Próximos passos sugeridos pra evoluir

- **v1.1**: adicionar `references/seo-content.md` (SEO técnico + content strategy)
- **v1.2**: adicionar `references/positioning.md` (April Dunford-style positioning frameworks)
- **v1.3**: scripts adicionais — funnel-calculator, channel-mix-optimizer
- **v1.4**: benchmarks vertical-específicos (`benchmarks-devtools.md`, `benchmarks-fintech.md`)
- **v2**: criar skill irmã `marketing-smb` com mesma arquitetura mas calibrada pra small business

## Calibragem

Os benchmarks em `benchmarks-saas.md` são **medianos US/EU**. Pra calibrar pro seu mercado:
- LatAm: ajustar CPLs absolutos pra baixo (~30–60% dos US)
- Vertical específica (devtools, fintech, etc.): substituir por benchmarks da vertical
- Adicionar `references/benchmarks-{vertical}.md` por cima quando relevante
