---
name: sites-e-apps
description: 'Skill Agent Criar Sites e Web Apps: projeta, constrói e refina sites, web apps completos multi-tela, landing pages, design systems, animações, Core Web Vitals, SEO técnico, favicon/logo/ícones e e-mails HTML responsivos usando geração linear inicial (casca funcional coerente) seguida de Raio-X real do que foi gerado e refinamento agêntico lógico em etapas essenciais e incorporadas sob demanda (design, textos/copy, funcionalidade, SEO/identidade, acessibilidade, motion e performance) com gates, loop e Dupla Chave de Parada. Não use para backend/APIs (backend-apis), padronização visual de app já pronto (padrao-visual), design gráfico/brandbook/CMYK (design-grafico), vídeos MP4 (video-code) nem copy sem layout.'
---
# Criação web e apps

Projete, construa e refine sites, web apps multi-tela, landing pages, design systems e e-mails HTML responsivos com foco em execução limpa, básicos essenciais sólidos e zero retrabalho.

## Mapa de referências e incorporação sob demanda

Comece com **1 ou 2 referências** da frente principal e incorpore novas referências (ou skills irmãs) apenas quando uma etapa exigir profundidade naquela frente:

| Frente / gatilho | Referência ou skill a incorporar | Recurso pareado |
| :--- | :--- | :--- |
| App multi-tela, fatias verticais, persistência `F5` e Dupla Chave | `references/arquitetura-de-app-completo.md` | `templates/app-manifest-template.json`, `scripts/check_anti_stub.py` |
| Design system, paleta, tipografia, grid e anticlichê de IA | `references/direcao-estetica-e-design-system.md` (ou `design-grafico` / `padrao-visual`) | `templates/checklist-entrega-ui.md` |
| Revisão visual, ruído, formulários, WCAG e segurança DOM | `references/auditoria-e-polimento-ui.md` | `templates/checklist-entrega-ui.md` |
| Landing page, hero, vídeo de dobra, scroll e SEO técnico | `references/landing-pages-e-conversao.md` | `templates/estrutura-landing-page.md` |
| Textos humanos, microcopy, headlines, oferta e objeções | Incorporar `escrita-humana` e/ou `copy-conversao` | Leitura real na tela |
| Transições, modais, drawers, molas e microinterações | `references/animacoes-e-microinteracoes.md` | `templates/checklist-auditoria-motion.md` |
| Pacotes UI, primitivos nativos vs. lib, estado servidor/URL | `references/bibliotecas-ui-confiaveis.md` | Validar `package.json` |
| Lentidão, LCP/INP/CLS, imagens, bundle, embeds e `bfcache` | `references/performance-core-web-vitals.md` | `templates/relatorio-core-web-vitals.md` |
| E-mail HTML transacional ou responsivo | `references/emails-html-responsivos.md` | Template na referência |
| Backend/API/banco/auth ou paralelismo/Auditor Cego | Incorporar `backend-apis` / `multi-agentes` | Contrato congelado |

## Motor de execução e escalonamento por nível

Classifique o porte do pedido antes de codar para não desperdiçar etapas em peças simples nem pular verificação real em apps completos (execução one-shot: assuma defaults sensatos do domínio com textos reais, sem *Lorem ipsum*, e registre suposições no bloco final):

- **Nível 1 (Componente, e-mail HTML ou ajuste pontual, teto de 2 rodadas):** abra 1 referência aplicável, implemente direto, valide build/render e responsividade (`360px`/`1440px`) + console limpo. **Gate (`PASS`):** 0 erros de build/console e requisito visual/funcional atendido; corrija cirurgicamente se reprovar.
- **Nível 2 (Landing page ou site institucional, teto de 3 rodadas por etapa):** execute **Casca Linear -> Raio-X Real -> Etapas Essenciais** (apenas frentes fora de `PRONTO`), seguindo a ordem **estrutura/fluxos -> textos + design -> identidade/SEO + responsividade/WCAG -> motion/CWV**.
- **Nível 3 (Web app completo multi-tela, teto de 3 rodadas por etapa):** crie `app-manifest.json` antes de codar, execute **Casca Linear -> Raio-X Real -> Etapas Completas** e feche somente após **Chave 1** mecânica (build + `scripts/check_anti_stub.py` + fluxos/persistência `F5` + prints `360px`/`768px`/`1440px`) + **Chave 2** Auditor Cego com `0` bloqueadores.

### Fase 1: Casca Linear Coerente
1. Inspecione `package.json` (peça confirmação explícita apenas antes de instalar novos pacotes), abra 1 ou 2 referências centrais e fixe direção inicial (arquétipo, superfícies, tipografia e CTA principal). Em Nível 3, crie `app-manifest.json` antes de codar.
2. Gere em uma única passada linear a **casca compilável e coerente**: estrutura de pastas, tokens base, layout principal, navegação/rotas e fluxo principal mínimo de pé, sem espremer acabamento profundo sob concorrência por atenção.

### Fase 2: Raio-X Real, Etapas Lógicas e Agent Loop com Gates
1. **Raio-X real (nunca presuma):** leia código e textos reais, rode build + `scripts/check_anti_stub.py`, abra o app servido e inspecione prints (`360px`/`768px`/`1440px`) + console/DOM. Classifique cada frente aplicável em `AUSENTE`, `RASO/GENÉRICO`, `PARCIAL` ou `PRONTO`: **fluxos**, **design**, **textos/copy**, **SEO/identidade**, **responsividade/WCAG** e **motion/CWV**.
2. **Etapas somente para o que falta:** crie etapas apenas para frentes abaixo de `PRONTO` que importam ao projeto, agrupando ajustes leves e dedicando etapa própria quando houver profundidade ou incorporação especialista (`escrita-humana`, `copy-conversao`, `design-grafico`, `padrao-visual`, `backend-apis`, `multi-agentes`).
3. **Loop cirúrgico com Gate (`PASS`/`CORRIGIR`, teto de 3 rodadas por etapa):** rode 1 etapa por vez, corrija apenas a causa raiz preservando o que já está `PRONTO` e revalide com evidência real (build, linter, Playwright, leitura crítica ou doc oficial) até `PASS`. Só abra nova etapa se uma correção expor defeito real.
4. **Fechamento comprovado ou saída limpa:** encerre em `PASS` com arquivos alterados e evidências reais (ou declarando explicitamente falta de headless/servidor). Se atingir o teto de rodadas (`2` no N1; `3` por etapa no N2/N3) com pendência bloqueante, interrompa o loop e entregue em `REVISAR` / `TETO_ATINGIDO` com placar exato das etapas e estado preservado.

## Básicos essenciais inegociáveis

1. **Zero quebrado:** build limpo, zero botão/link/filtro/formulário morto, zero erro de console/rede (`>= 400`)/hidratação, página `404` tratada e links externos com `rel="noopener noreferrer"`.
2. **Estados e formulários reais:** loading (skeleton espelho), vazio com ação útil, erro recuperável, sucesso, offline, validação clara, trava contra duplo envio e persistência após `F5` quando houver estado.
3. **Design e texto humano:** 1 ação primária clara em 3s, contraste WCAG 2.2 AA, zero cara de template ou clichê de IA e microcopy direto orientado à ação.
4. **Responsividade e acessibilidade:** zero overflow horizontal em `360px`/`768px`/`1440px`, alvos mobile `>= 44px`/`48px`, navegação integral por teclado (`:focus-visible`, `inert` em modais) e semântica (`<button>` para ação, `<a>` para rota).
5. **Identidade, SEO e ícones:** `<title>`, `meta description`, `canonical`, Open Graph + `twitter:card` por rota (`robots.txt`, `sitemap.xml` e `JSON-LD` em sites públicos), `favicon.svg` + `favicon.ico` + `apple-touch-icon` + `site.webmanifest`, logo/wordmark SVG com `currentColor` (sem `<h1>` na logo) e família única de ícones (`lucide-react` ou `@phosphor-icons/react`).
6. **Fluidez e estabilidade:** dimensões reservadas em mídia contra CLS, animações só em `transform`/`opacity` respeitando `prefers-reduced-motion` e carregamento otimizado do LCP.

## Autonomia Investigativa, Teste Próprio e Bloco Final

- **Diagnóstico e teste próprio:** rode o Raio-X real (build, `scripts/check_anti_stub.py`, console/rede, fluxos interativos, estados vazio/erro, persistência `F5` e prints `360px`/`768px`/`1440px`) antes de declarar qualquer frente `PRONTO`; consulte documentação oficial em dúvidas de API, WCAG ou CWV.
- **Correção cirúrgica:** ajuste somente a causa raiz comprovada e revalide em loop dentro do teto do nível até `PASS`, preservando o restante estável.
- **Bloco final obrigatório (dúvidas e premissas):** não pause o one-shot para fazer perguntas de refinamento. Ao final da entrega, inclua sempre um bloco curto **Dúvidas e premissas assumidas** listando premissas adotadas (stack, textos/marca, dados fictícios, rotas, SEO ou integrações), limitações do ambiente (ex.: ausência de headless) e pontos em aberto para decisão do usuário (se não houver pendências, informe em 1 linha).
