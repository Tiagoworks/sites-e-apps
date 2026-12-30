# Checklist pré-entrega de UI

## Hierarquia, tipografia e tokens

- [ ] Ação primária da tela é identificada em menos de 3 segundos.
- [ ] Cor de marca aparece apenas em foco, seleção ativa e CTA principal (sem botões secundários competindo).
- [ ] Zero pílulas decorativas sem função, contadores duplicados, sombras redundantes ou gradientes genéricos de IA.
- [ ] Teto tipográfico respeitado (no máximo 2 famílias principais + 1 monoespaçada) e `tabular-nums` em métricas e tabelas.
- [ ] Blocos de leitura longa respeitam medida entre `60ch` e `72ch`.
- [ ] Raios concêntricos aplicados em elementos aninhados (`radius_interno = max(0, radius_externo - padding)`).
- [ ] Tokens `--surface-*`, `--text-*` e `--border-*` (`rgba` ou `oklch`) consistentes em claro e escuro.

## SEO, favicon, logo e ícones

- [ ] `<title>`, `meta description`, `canonical`, Open Graph (`og:title`, `og:description`, `og:type`, `og:url`, `og:image`) e `twitter:card` configurados por rota (mais `robots.txt`, `sitemap.xml` e `JSON-LD` em sites públicos).
- [ ] Ícones de navegador e PWA presentes e válidos: `favicon.svg`, fallback `favicon.ico`, `apple-touch-icon` (`180x180`) e `site.webmanifest` com cores da marca.
- [ ] Logo ou wordmark em SVG limpo com `alt`/rótulo acessível, contraste válido em tema claro e escuro (`currentColor` ou variantes) e link para `/` sem roubar o `<h1>` da página.
- [ ] Família única de ícones vetoriais (`lucide-react` ou `@phosphor-icons/react`), sem misturar conjuntos nem incluir ícones puramente decorativos.

## Contraste, semântica e acessibilidade

- [ ] Contraste WCAG 2.2 AA válido em texto normal (`>= 4.5:1`), texto grande (`>= 24px` normal ou `>= 18.66px` bold com `>= 3:1`), ícones funcionais e bordas interativas (`>= 3:1`).
- [ ] Semântica correta: `<button>` para ações e `<a>` com `href` para navegação.
- [ ] Botões só com ícone possuem `aria-label` descritivo.
- [ ] Hierarquia de headings sequencial (`h1` -> `h2` -> `h3` sem pular níveis).
- [ ] Feedbacks dinâmicos e mensagens de erro usam `aria-live` adequado (`polite` ou `assertive`).
- [ ] Navegação completa por teclado (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`) com `:focus-visible`, foco nunca coberto (`WCAG 2.2 2.4.11`), fundo bloqueado com `inert` e retorno de foco ao gatilho ao fechar modais e popovers.
- [ ] Alvos de clique no desktop (`24px` a `32px`) e área de toque mobile (`44x44px` iOS / `48x48px` Android via `::after`) respeitados.

## Responsividade, estados reais e fluidez

- [ ] Breakpoints validados (`< 640px`, `640px a 1023px`, `1024px a 1279px`, `>= 1280px` com container máximo `1200px` a `1440px`) e zero overflow horizontal.
- [ ] Containers flex e grid usam `min-w-0` e textos longos tratados (`truncate` ou `break-words`).
- [ ] Estados completos implementados: carregando (skeleton espelho), vazio com ação útil, erro recuperável, offline e bloqueio de duplo envio.
- [ ] Nenhum uso de `transition-all`, `will-change: transform` em listas longas ou `backdrop-blur` pesado em scroll contínuo.
- [ ] Apenas 1 biblioteca de primitivos headless em uso no projeto (sem misturar Radix, Base UI e React Aria).

## Integridade de app completo (Dupla Chave)

- [ ] `app-manifest.json` com 100% das rotas e fatias verticais em status `APROVADO`.
- [ ] Chave 1 Mecânica aprovada: build limpo + `scripts/check_anti_stub.py --strict-manifest` zerado + zero controle morto.
- [ ] Fluxos reais validados no Playwright em `360px`, `768px` e `1440px`, incluindo persistência de estado após recarga (`F5`).
- [ ] Zero erros de console, exceções não tratadas, falhas de rede (`>= 400`) ou erros de hidratação.
- [ ] Chave 2 aprovada: Auditor Inteligente Cego revisou os prints reais e o app rodando e emitiu `0` bloqueadores.
