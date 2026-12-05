# Construir a identidade de uma marca

Método para sair de "a marca está na cabeça de alguém" para **`marca.json` + guia de marca** aprovados. Serve a qualquer mercado, país e porte. A pessoa responsável pela marca decide; você propõe, justifica e mede.

**Regra de ouro:** cada decisão tem um **porquê ligado ao público e ao posicionamento**, não ao gosto. Cor, fonte e voz que você não consegue justificar em uma frase são palpite.

## 0. Entrada mínima (pergunte só o que faltar)

- O que a empresa faz, para quem, e em qual mercado/país (`marca.descricao`, `mercado.*`).
- Quem decide e aprova (`operacao.aprovacao`).
- Já existe algo: logo, cores, site, materiais? Liste e meça o que existe antes de propor mudança. **Identidade existente não se redesenha sem pedido.** Extraia os valores reais (hex do logo, fontes do site) e registre.
- Concorrentes ou referências que o usuário admira e que odeia (três de cada), com o motivo.
- Restrições: acessibilidade exigida, uso em impressão, idiomas, marca registrada.

## 1. Essência (meia página, não mais)

| Item | Pergunta | Teste |
|---|---|---|
| Promessa | O que o cliente passa a conseguir fazer? | Dá para medir ou observar? |
| Posicionamento em uma frase | `[público em situação] → [alternativa que usa hoje] → [diferença observável]` | Um concorrente poderia assinar a mesma frase? Se sim, reescreva |
| Personalidade | Três adjetivos, cada um com um limite ("direta, nunca ríspida") | Cada adjetivo exclui algo concreto? |
| Valores de comunicação | O que a marca sempre faz e nunca faz ao falar | Dá para checar numa peça pronta? |

## 2. Identidade visual

### 2.1 Cor

Defina **papéis**, não uma lista de cores bonitas:

| Papel | Chave no `marca.json` | Regra |
|---|---|---|
| Primária | `cores.primaria` | A cor que o leitor associa à marca; aparece em toda peça (barra, numerais, CTA, destaque). Uma só |
| Secundária | `cores.secundaria` | Superfície escura ou segundo plano de apoio (ex.: cartão em modo escuro, rodapé) |
| Destaque | `cores.destaque` | Atenção/alerta e acentos pontuais; nunca protagonista |
| Fundo | `cores.fundo` | Decida se o fundo é só branco/preto puro ou se admite tons; registre os permitidos e os proibidos |
| Texto | `cores.texto` | Tinta sobre o fundo claro |
| Apoio (opcional) | `cores.apoio` | Lista de 3 a 8 cores para distinguir séries e categorias, sem significado de estado |

Como escolher a primária: parta do **setor e da emoção que a marca precisa evocar** (confiança, energia, calma, precisão, calor), observe o que os concorrentes já ocupam (diferenciar vale mais que combinar) e confira **cultura**: o mesmo matiz significa coisas diferentes em países diferentes. Teste a primária em quatro situações reais: botão com texto branco, texto sobre fundo branco, sobre fundo preto e miniatura de 40 px.

**Contraste (obrigatório, medido):** razão de contraste WCAG ≥ 4,5:1 para texto normal e ≥ 3:1 para texto grande e ícones, nos pares que a marca realmente usa (texto × fundo, branco × primária no botão, primária × fundo escuro). Se a primária não passa em algum par, defina a **variante** (clara para fundo escuro, escura para texto sobre claro) em vez de forçar. O script `scripts/validar_marca.py` calcula os pares principais.

**Escala semântica separada da marca.** Estados (bom, em andamento, atenção, ruim, grave, nulo) têm cores próprias e universais para o leitor (verde, azul, amarelo/lima, laranja/coral, vermelho, cinza). Se a primária da marca coincide com uma delas, escolha qual papel fica com a cor e dê à outra um tom distinguível, e registre.

### 2.2 Tipografia

- **Uma família para títulos e outra (ou a mesma) para texto**, no máximo duas. Prefira famílias com licença que permita uso comercial e web (por exemplo, famílias abertas do Google Fonts); registre a fonte da licença.
- Confirme que a família tem os **pesos** que a regra usa (400 corpo, 500–600 subtítulo, 600 título). Se só tem 400 e 700, ajuste a régua e registre.
- Confirme que cobre os **caracteres do idioma** do mercado (acentos, ñ, ç, alfabetos não latinos).
- Régua de pesos e tracking por elemento (título, número-herói, subtítulo, corpo, rótulo): copie a do `infograficos` (`references/regras-e-fluxo.md`, regra 8) e ajuste.
- Fonte de apoio ou de destaque (serifada, manuscrita, monoespaçada): só se tiver função definida (uma ou duas palavras-chave, rótulo curto, citação); nunca em corpo nem em texto pequeno.
- **Fontes com licença incerta não entram no repositório**: cite onde baixar.

### 2.3 Logo

- Variantes mínimas: **para fundo claro** e **para fundo escuro** (`logo.claro`, `logo.escuro`), em SVG quando possível, mais versão só-ícone para avatar.
- **Área de respeito** (margem livre = altura de uma letra do logo, por exemplo) e **tamanho mínimo** (em px e em mm).
- Proibido: recolorir, esticar, girar, aplicar sombra, recortar de print, pôr sobre fundo sem contraste.
- Quando o logo perde contraste (mesma cor do fundo), escolha a variante pelo contraste medido; se nenhuma passar, a base do logo é decisão de marca: pergunte.

### 2.4 Elementos de apoio

Gradiente (se houver, com as paradas e o ângulo), componentes (botão CTA: cor, texto, raio; tag/pill; cartão), padrões de fundo, iconografia (uma família, espessura de traço), estilo de imagem (fotografia real, ilustração, 3D; tratamento de cor), mascote ou personagem (se houver: função, o que nunca faz, quando entra). Registre cada um com valor exato.

## 3. Identidade verbal

Preencha no guia as cinco decisões da voz (tratamento, personalidade com limites, capitalização/emoji/pontuação, recursos retóricos, posicionamento em uma frase) e acrescente:

- **Tagline** e, se houver, assinatura de relacionamento e biblioteca de microfrases.
- **Vocabulário**: termos que a marca usa e termos que evita (`marca.palavras_evitar`), com a razão (jargão, promessa não comprovável, termo ofensivo no mercado-alvo).
- **Dois exemplos antes/depois** de um texto real (da marca ou do setor) reescrito na voz definida. Voz sem exemplo vira adjetivo.
- **Regras por canal** (site, e-mail, rede social, anúncio, suporte): o que muda de tom e o que nunca muda.
- **Regras de afirmação**: número, prazo, garantia e comparação só com fonte e aprovação (promessa regulada em saúde, finanças, educação etc. segue a lei do país).

## 4. Formato do marca.json

Formato único usado por toda a suíte de skills (`MARCA_CONFIG`; padrão `$PROJETO_RAIZ/marca.json`):

```json
{
  "nome": "Empresa Exemplo",
  "site": "https://exemplo.com",
  "cores": {
    "primaria": "#2563EB",
    "secundaria": "#0F172A",
    "destaque": "#F59E0B",
    "fundo": "#FFFFFF",
    "texto": "#111827",
    "apoio": ["#7CDEF8", "#94ABFF", "#BC83FF", "#FC7EBB"]
  },
  "fontes": {"titulo": "Inter", "texto": "Inter"},
  "logo": {"claro": "logo-claro.svg", "escuro": "logo-escuro.svg"}
}
```

Regras: hex de 6 dígitos com `#`; `apoio` é opcional; caminhos de logo **relativos ao `marca.json`**; `fontes` com o nome exato da família. Campos extras (ex.: `tagline`, `handle`) podem ser acrescentados; os scripts ignoram o que não conhecem. Há um exemplo em [`marca.exemplo.json`](marca.exemplo.json).

## 5. Guia de marca

Copie [`guia-de-marca.modelo.md`](guia-de-marca.modelo.md) para o projeto e preencha: essência, valores visuais (apontando para o `marca.json`), voz com exemplos, regras de uso (inclusive "Nunca"), onde estão os ativos, autoria (quem assina o quê), personas e histórico de decisões com data e responsável.

## 6. Validação e aprovação

1. `python3 scripts/validar_marca.py marca.json` — formato, hex válidos, logo existente, contraste dos pares principais.
2. **Prova renderizada**: monte uma peça de teste (um infográfico e um slide com a skill `infograficos`/`carrossel`) com a identidade e olhe: leitura em celular, logo claro e escuro, botão, uma tabela e um gráfico de três séries.
3. Mostre ao responsável: decisões, justificativas, o que mudou em relação ao que existia e o que ainda é hipótese. **Só grave como vigente depois da aprovação**, com data e nome no histórico do guia.

## 7. Aplicar a identidade (modo consulta)

- Consulta ("qual é a cor do CTA?"): responda do `marca.json`/guia, citando o campo; não derive.
- Julgamento ("isso está na marca?"): confira cor (hex exatos), fonte e peso, logo (variante e área), voz (checklist das cinco decisões), autoria e "Nunca". Entregue `item | critério | estado (conforme / desvio confirmado / hipótese / não avaliado) | ajuste`.
- Pedido que contraria a identidade vigente: aponte o conflito, proponha a alternativa e siga se o responsável mantiver; registre como escolha da peça, sem virar regra.
