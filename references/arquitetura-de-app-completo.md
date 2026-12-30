# Arquitetura de app completo (motor por etapas e ativadores)

Use esta referência sempre que o pedido exigir um **web app completo multi-tela** ou plataforma interativa real, independentemente de o usuário citar qualquer app de referência.

## 1. Separação de poderes, Dupla Chave e Gate de Loop

Quem constrói **nunca** tem autonomia para declarar o app concluído no achismo:

- **Papel do Construtor:** implementa cada etapa e só pode marcar itens no `app-manifest.json` como `PRONTO_PARA_AUDITORIA`.
- **Chave 1 (Piso Mecânico, custo zero de IA):** `build` limpo + `python3 scripts/check_anti_stub.py --root <dir> --manifest app-manifest.json` zerado + Playwright E2E rodando os fluxos reais em `360px`, `768px` e `1440px` (incluindo recarga `F5`, zero erro de console, rede ou overflow). Se falhar, volta direto ao Construtor sem chamar IA.
- **Chave 2 (Auditor Inteligente Cego, com poder de veto):** subagente novo com janela 100% limpa (sem ler o histórico nem justificativas de quem codou). Recebe apenas: (1) pedido original do usuário, (2) `app-manifest.json`, (3) prints reais em `360px`/`768px`/`1440px` e (4) acesso ao app rodando.
- **Ônus da prova invertido:** a missão do Auditor Cego é **provar por que o app ainda não está pronto**, citando rota, fluxo, arquivo ou print. Ele julga completude de produto, profundidade real vs. fachada rasa, acabamento visual, **filtro anti-vício de cor de IA**, **violação de DRY/Globalização** (componente duplicado ou cor literal fora dos tokens) e resistência fora do caminho feliz.
- **Gate de Loop (3 saídas binárias ao fim de cada volta):**
  1. `CONTINUAR LOOP`: ainda existe fatia `PENDENTE` no manifesto, **OU** `Chave 1 > 0` falhas, **OU** `Chave 2 > 0` bloqueadores novos.
  2. `MUTAR ESTRATÉGIA` (anti-ciclo burro): o mesmo erro ou bloqueador voltou `2` voltas seguidas -> proibido repetir o mesmo tipo de patch; troque a abordagem técnica ou isole a causa raiz antes de tentar de novo.
  3. `FECHAR LOOP`: apenas quando `Manifesto 100% APROVADO` + `Chave 1 == 0` + `Chave 2 == 0 bloqueadores` (ou `2` rodadas seguidas sem bloqueador novo por convergência), **OU** em **checkpoint honesto (`REVISAR` / `TETO_ATINGIDO`)** ao atingir o teto de `3 rodadas` por etapa (`SKILL.md`) ou limite físico do turno (preservando o `app-manifest.json` no disco e reportando o placar real `X de Y fatias aprovadas`).

## 2. Globalização e DRY desde a Etapa 1 (Fonte Única de Verdade)

Regra mestra: **toda definição usada em mais de 1 tela tem 1 única fonte global; páginas só compõem, nunca redefinem.**

- **Tokens globais únicos (`tokens.css`):** cores, bordas, raios, espaçamentos, `z-index` (`--z-sticky` a `--z-toast`), durações/easings e largura de container. Proibido cor literal (`#...`, `rgb(...)`, `bg-blue-600`) ou `z-[9999]` dentro de páginas/features.
- **Moldes globais de UI (`ui/`):** `Button`, `Input`, `Modal`, `Drawer`, `Popover`, `Card`, `Badge`, `Table`, `Toast`, `Avatar`, `Skeleton`, `AppShell`, `PageHeader`, `EmptyState` e `ErrorState` existem em 1 único lugar com `variant`/`size` fechados.
- **DRY de dados, rotas e regras:** `Schema-First` (tipos inferidos do schema), mapa central de `routes` e `queryKeys`, 1 único `apiClient` (auth, retry, timeout, erro padronizado), funções puras de domínio/permissão (`policies/`), dicionário único de metadados de status, hooks genéricos de listagem (`useQueryFilters`, `useCursorPagination`), catálogo central de mensagens/`i18n`, 1 biblioteca de ícones e factories centrais de teste.
- **Regra da 2ª ocorrência:** apareceu o mesmo bloco visual ou padrão lógico em 2 telas -> extrai para molde global antes de copiar pela 3ª vez.

## 3. Motor agêntico em 5 etapas (com Trava de Etapa)

1. **Etapa 0 (Contrato e Manifesto):** criar `app-manifest.json` (a partir de `templates/app-manifest-template.json`) com todas as rotas, entidades, fatias verticais, ações e estados iniciando como `PENDENTE`, mais contrato de dados congelado (`Schema-First` + `Repository Pattern` + mapa de `routes`/`queryKeys`).
   - *Trava de Etapa 0:* manifesto e contrato gravados no disco.
2. **Etapa 1 (Fundação Global e App Shell):** montar tokens globais, moldes `ui/`, shell persistente, navegação adaptativa, rotas/deep links, camada de estado/cache/auth e `apiClient` único (sem construir features ainda).
   - *Trava de Etapa 1:* build limpo + shell navegável sem overflow em `360px`, `768px` e `1440px`.
3. **Etapa 2 (Dados, Cache e Persistência):** conectar repositório/API, `Optimistic UI` com rollback, invalidação de cache e persistência real pós-`F5`.
   - *Trava de Etapa 2:* mutação responde de imediato e sobrevive a recarga `F5`.
4. **Etapa 3 (Loop Autônomo de Fatias Verticais):** pegar a próxima fatia `PENDENTE` -> construir compondo os moldes globais -> rodar Chave 1 -> marcar `PRONTO_PARA_AUDITORIA` -> aplicar o Gate de Loop até zerar pendências.
   - *Trava de Etapa 3:* `check_anti_stub.py == 0` + Playwright verde em todas as fatias.
5. **Etapa 4 (Endurecimento e Chave 2):** rodar Auditor Cego com prints reais e app em execução. Se houver bloqueador, reabrir fatia no manifesto e voltar para a Etapa 3 pelo Gate de Loop.
   - *Trava Final:* `app-manifest.json` 100% `APROVADO` (`--strict-manifest` verde) + Chave 2 aprovada.

## 4. Ativadores básicos e essenciais (sempre ativos)

Ative automaticamente estes parâmetros em todo app completo (sem precisar repetir teoria):

- **Estrutura, Rotas e Contrato:** `Vertical Slice Architecture`, `Single Source of Truth (DRY)`, `Persistent App Shell`, `Adaptive Navigation (Rail / Drawer / Bottom Tab)`, `Navigation API`, `URL-as-Source-of-Truth`, `Deep Linking`, `Scroll Restoration`, `Schema-First Validation`, `Repository / Adapter Pattern`, `Route Guards & Session Auth`, `Error Boundaries`, `Graceful Degradation`.
- **Responsividade e Layout:** `Mobile-First Breakpoints (<640 / 640-1023 / 1024-1279 / >=1280)`, `Fluid Sizing (clamp())`, `Container Queries (@container)`, `Container Style Queries`, `CSS Grid & Subgrid`, `CSS @scope`, `CSS :has()`, `CSS Cascade Layers (@layer)`, `Intrinsic Layout (minmax / auto-fit)`, `Dynamic Viewport Units (svh / dvh)`, `Safe-Area Insets (env(safe-area-inset-*))`, `Reading Measure (60ch-72ch)`, `Sticky Protection (overflow-x: clip)`, `Flex Overflow Guard (min-w-0)`, `Zero Horizontal Overflow`, `Touch Hitbox (44px iOS / 48px Android via ::after)`.
- **Design System, Cor e Tipografia:** `60-30-10 Color Ratio`, `Tinted Neutrals (OKLCH)`, `Brand Tonal Ramp (--brand-subtle / --on-brand)`, `Lightness Elevation (Dark Mode)`, `Achromatic Chrome for Media-Heavy UI`, `Semantic Design Tokens (Surface / Text / Border / Brand / Status / Z-Index)`, `Light/Dark Mode (color-scheme + theme-color)`, `Surface Elevation Ladder (Canvas -> Chrome -> Base -> Elevated -> Overlay)`, `Concentric Border Radii`, `4px/8px Spacing Scale`, `Modular Type Scale (Max 2 Families + 1 Mono)`, `Tabular Numerals (tabular-nums)`, `text-wrap: balance / pretty`, `font-size-adjust`, `contrast-color()`, `Single Primary Action Hierarchy`, `Compound Components`.
- **UX e Estados:** `Finite State Machine per View (Loading / Empty / Error / Success / Offline)`, `Zero-CLS Matching Skeletons`, `Actionable Empty States`, `Recoverable Error States + Retry`, `Optimistic Feedback`, `Double-Submit Prevention (Pending / Disabled)`, `Progressive Disclosure`, `Undo / Toast Queue`, `Destructive Action Separation + Confirmation Friction`, `Autosave & Unsaved Changes Guard`, `Verb-First Microcopy`, `Zero Dead Controls`.
- **Formulários e Entrada:** `Explicit <label> + aria-invalid + aria-describedby`, `Validate-on-Blur + Revalidate-on-Change`, `Focus First Invalid Field on Submit`, `Semantic autocomplete & inputmode`, `field-sizing: content`, `Input Masking & Paste Handling`, `File Dropzone + Type/Size Guards`, `Debounced Async Validation`.
- **Animação e Microinterações:** `GPU-Compositor Only (transform / opacity)`, `Interruptible Transitions & Spring Physics`, `Ease-Out Entrances / Ease-In-Out Repositioning`, `CSS Anchor Positioning`, `Origin-Aware Popovers (transform-origin)`, `View Transitions API (:active-view-transition)`, `Exclusive Accordions (<details name="...">)`, `Grid-Template-Rows Accordion (0fr -> 1fr)`, `@starting-style + transition-behavior: allow-discrete` (progressivo), `Tactile Press Feedback (scale(0.98))`, `Hover Media Guard`, `No scale(0) Entry`, `Stagger Cap (<=250ms)`, `prefers-reduced-motion Fallback`.
- **Estado, Dados e Persistência:** `Server State vs. Client UI State`, `Optimistic UI + Automatic Rollback`, `Cache Invalidation & Sync`, `Stale-While-Revalidate (SWR)`, `Intent Prefetching`, `Request Deduplication`, `AbortController Cancellation`, `Debounced / Throttled Queries`, `Idempotency Keys`, `State Persistence Across Reload (F5)`, `Exponential Backoff + Jitter`.
- **Performance e Plataforma Web:** `LCP 4-Part Optimization`, `INP 3-Phase Optimization`, `Long Animation Frames API (LoAF)`, `Speculation Rules API (prefetch / prerender)`, `CLS Zero-Shift Reservation`, `fetchpriority="high" vs. loading="lazy"`, `content-visibility: auto`, `Route & Component Code Splitting`, `Parallel Fetching (Promise.all / Suspense)`, `Facade Pattern for Heavy Embeds`, `bfcache Preservation (pagehide)`, `Memory Leak Cleanup`.
- **Acessibilidade (WCAG 2.2) e Segurança:** `WCAG AA Contrast (4.5:1 / 3:1)`, `WCAG 2.2 Focus Not Obscured (2.4.11) / Dragging Alternative (2.5.7) / Target Size (2.5.8)`, `Semantic HTML (<button> vs. <a>)`, `Skip to Content`, `inert Attribute`, `Focus Trap + Focus Return`, `Roving Tabindex`, `ARIA Live Regions`, `Native <dialog> & Popover API`, `Trusted Types / Sanitizer API (setHTML())`, `DOM/XSS Sanitization`, `URL Protocol Whitelisting`, `rel="noopener noreferrer"`, `CSP / CSRF / SameSite / Partitioned Cookies (CHIPS)`, `Passkeys / WebAuthn`, `translate="no"`.

## 5. Ativadores essenciais por mecânica (detecção automática)

Ligue automaticamente apenas os blocos cuja mecânica existe no pedido do usuário:

- **Listas Grandes e Feeds:** `Windowed Virtualization`, `Cursor-Based Pagination`, `Dynamic Row Measurement`, `Sticky Section Headers`, `Pull-to-Refresh`, `Intercepting / Modal Routes`.
- **Mídia (Imagem, Áudio e Vídeo):** `Aspect-Ratio Locking`, `BlurHash / Dominant Color Placeholder`, `Responsive Media (AVIF / WebP / srcset / sizes)`, `Viewport-Aware Single Video Autoplay`, `Persistent Mini-Player`, `Adaptive Bitrate (HLS / DASH)`, `Chunked / Resumable Upload`, `Client-Side Image Compression & EXIF Stripping`, `Optimistic Media Preview (ObjectURL + Revoke)`.
- **Tempo Real, Local-First e Mensageria:** `WebSocket / SSE Live Sync`, `Local-First Sync Engine (Server-Authoritative Mutators + Row Diffs)`, `Live Reactive Client Queries`, `OPFS (Origin Private File System) + StorageManager.persist()`, `Presence & Typing Indicators`, `Unread Counters & Read Receipts`, `Offline Queue + Reconnect Sync`, `Cross-Tab Sync (BroadcastChannel)`, `Threaded Comments + Lazy Replies`.
- **Busca e Descoberta:** `Faceted Search + URL Query Sync`, `Instant Typeahead + Highlighting`, `Recent Searches & Saved Filters`, `Zero-Results Recovery`, `Command Palette (Cmd+K)`.
- **Pagamentos e Finanças:** `Guest-to-Auth Cart Merge`, `Idempotent Checkout`, `Payment Polling / 3DS / Pix State Machine`, `Integer-Cent Money Math`, `Proration & Billing Portal UX`.
- **Editores Ricos, Canvas e Colaboração:** `Block-Based Rich Editor`, `Mentions & Slash Commands`, `CRDT / Operational Transformation`, `Multiplayer Cursors`, `Conflict Resolution UI`, `Infinite Canvas (Pan / Zoom / Spatial Indexing)`, `View Transitions API (:active-view-transition)`.
- **Streaming de IA:** `Token Streaming UI (SSE / ReadableStream / Web Streams)`, `Incremental Markdown & Code Rendering`, `Stick-to-Bottom with User-Scroll Lock`, `Stop / Regenerate / Branching Tree`, `Tool-Call Traces`, `Split-Pane Live Preview`.
- **Dados Densos, BI e Mapas:** `High-Density Data Grid (Pinned / Resize / Multi-Sort / Bulk Actions / Export)`, `Canvas/WebGL Charting`, `Cross-Filtering`, `Interactive Vector Maps (Clustering / Viewport Querying)`, `Kanban / Calendar / Timeline Drag Views`.
- **Internacionalização e PWA:** `i18n / l10n Extraction`, `RTL Logical Properties (inline-start / block-end)`, `Intl API (Currency / DateTime / PluralRules)`, `Timezone-Aware Display`, `PWA Manifest + Service Worker`, `Contextual Push Permission`, `LGPD / GDPR Consent & Data Export UX`.
