# identidade-de-marca

> Skill para agentes de IA (Claude Code, Codex, Antigravity e outros que leem `SKILL.md`) · grupo **Design e visual**
> Autor: **Dionatha Rodrigues - Club Martech** · licença MIT

Construir e aplicar a identidade de qualquer marca: cores, tipografia, logo, voz, personas, autoria (institucional × pessoal), mascote e regras de uso, com resultado em marca.json + guia de marca.

**Quando usar.** Use para "criar a identidade", "cores da marca", "logo", "fonte", "tom de voz", "brand book", "isso está na marca?", "tagline", "personas", "meme/humor", "auditoria de marca", "marca pessoal", "endosso", "naming".

**Quando não usar.** NÃO use para texto de site (`redacao-editorial`), auditoria de texto (agente revisor) nem para peças que já embutem a marca (`infograficos`, `carrossel`, `imagens-de-destaque`).

Funciona para qualquer empresa, nicho, mercado e país: o que é do seu negócio vem da configuração abaixo,
não do texto da skill.

## Como usar

1. Abra o agente na raiz do projeto; se já houver logo, cores ou site, deixe-os na pasta para a skill medir antes de propor.
2. Peça para construir, auditar ou aplicar a identidade dizendo o que a marca faz, para quem fala e em que canais aparece.
3. Valide o resultado: a skill grava marca.json e o guia de marca, e confere contraste e coerência com scripts/validar_marca.py.
4. Antes de usar em peça pública, passe por revisão humana; mudança de marca vigente só com decisão registrada do responsável.

## Exemplo

**Pedido ao agente:**

> Somos uma clínica de fisioterapia em Porto Alegre com dois sócios. Quero definir cores, voz e quem assina os posts, sem parecer clínica fria.

**O que você recebe:**

marca.json com primária, secundária, destaque, fundo e texto (contrastes conferidos: texto sobre fundo acima de 4,5:1); duas famílias tipográficas livres para uso comercial; regras de voz (tratamento por você, termos a evitar); decisão de autoria (posts de dica assinados pela fisioterapeuta, institucionais pela marca); lista de 'Nunca' e prova renderizada em um slide e um infográfico de teste.

**Script da skill, para conferir instalação e opções** — rode dentro da pasta da skill (`identidade-de-marca/` neste repositório ou `~/.claude/skills/identidade-de-marca/` depois de instalar):

```bash
python3 scripts/validar_marca.py references/marca.exemplo.json
```

## O que vem no repositório

```
SKILL.md
references/
  construir-identidade.md
  contexto-do-projeto.md
  estrategia-de-marca.md
  guia-de-marca.modelo.md
  humor-e-memes.md
  interface.md
  marca.exemplo.json
scripts/
  validar_marca.py
```

## Configuração

## Contexto do projeto

A skill se adapta ao seu negócio, mercado e país pelo arquivo `CONTEXTO-DO-PROJETO.md` na raiz do projeto
(ou o caminho em `CONTEXTO_PROJETO`). O modelo completo vem neste repositório
(`CONTEXTO-DO-PROJETO.modelo.md`); a skill lê só os campos abaixo. Se faltar algum, o agente pergunta só o que
a tarefa precisa e oferece gravar — nunca inventa.

| Campo | O que é / exemplo |
| --- | --- |
| `marca.nome` | Empresa Exemplo |
| `marca.site` | https://exemplo.com |
| `marca.descricao` | uma frase sobre o que a empresa faz e para quem |
| `marca.tom_de_voz` | ex.: direto e próximo; técnico e sóbrio; divertido |
| `marca.palavras_evitar` | termos que a marca não usa |
| `marca.config_visual` | caminho do `marca.json` (paleta, fontes, logo) |
| `mercado.idioma` | ex.: pt-BR, pt-PT, es-MX, en-US |
| `mercado.paises` | ex.: Brasil; Portugal; México; Estados Unidos |
| `mercado.segmento` | ex.: educação, SaaS B2B, varejo, saúde |
| `mercado.modelo` | B2B, B2C ou B2B2C |
| `publico.principal` | quem compra/usa, em uma frase |
| `publico.dores` | 3 a 5 dores |
| `oferta.produtos` | lista curta com nome e para quem |
| `operacao.aprovacao` | quem aprova antes de publicar |
| `operacao.repositorio_ativos` | onde ficam imagens, vídeos, sons (ver `ATIVOS_DIR`) |

Detalhes, exemplos e o que acontece sem cada campo: `references/contexto-do-projeto.md` dentro da skill.

### Variáveis de ambiente

| Variável | Obrigatória | Segredo | Para que serve | Como preencher |
| --- | --- | --- | --- | --- |
| `MARCA_CONFIG` | não | não | Caminho do `marca.json` (paleta, fontes, logo). | scripts/validar_marca.py aceita também o caminho como argumento Ex.: `/caminho/marca.json`. |
| `PROJETO_RAIZ` | não | não | Raiz do seu projeto. | padrão: diretório atual Ex.: `/caminho/do/projeto`. |

## Identidade visual (`marca.json`)

Os scripts e modelos visuais leem cores, fontes e logo do `marca.json` (caminho em `MARCA_CONFIG`; padrão
`marca.json` na raiz do projeto). Sem ele, usam uma paleta neutra e avisam. Partida: `marca.exemplo.json`
deste repositório. Para criar a identidade do zero, use a skill
[`identidade-de-marca`](https://github.com/clubmartech/skill-identidade-de-marca).

## Requisitos

**Python 3.10+** — os scripts usam só a biblioteca padrão.

## Instalação

```bash
gh repo clone clubmartech/skill-identidade-de-marca
cd skill-identidade-de-marca
./instalar.sh                                  # Claude Code, para você (~/.claude/skills)
./instalar.sh claude --projeto ~/meu-projeto   # só num projeto (recomendado: já prepara o contexto)
```

Outros agentes: `./instalar.sh codex` (`~/.agents/skills`), `./instalar.sh antigravity`
(`~/.antigravity/skills`) ou `./instalar.sh todos`. Qualquer agente que leia `SKILL.md` com frontmatter
`name` + `description` funciona: copie a pasta da skill para onde ele procura skills.

Versão já instalada é guardada ao lado como `.<nome>.antes-<data>`; nada é apagado.

Com `--projeto`, o instalador também cria no projeto o `CONTEXTO-DO-PROJETO.md` (a partir do modelo) e o
`marca.json` (a partir do exemplo), **só se ainda não existirem**. Preencha os dois com os dados do seu negócio.

Em terminal interativo, o `instalar.sh` pergunta cada variável do `.env.example` e grava em
`~/.config/skills/skills.env` (permissão 600); as chaves de API que os scripts sabem ler do Keychain do macOS
podem ir para lá. Para carregar as variáveis em todo terminal:

```bash
echo '[ -f "$HOME/.config/skills/skills.env" ] && source "$HOME/.config/skills/skills.env"' >> ~/.zshrc
```

Prefere à mão? `cp .env.example .env`, preencha e rode `set -a; source .env; set +a` antes dos scripts.

Depois, abra uma sessão nova do agente.

## Como conferir

1. Abra uma sessão nova e peça algo que case com "Quando usar".
2. O agente deve carregar a skill `identidade-de-marca` (no Claude Code, `/skills` lista as instaladas).
3. Rode um script com `--help` para conferir dependências e variáveis antes do uso real.

## Skills relacionadas

Da mesma suíte (cada uma tem repositório próprio e todas estão em [`Skills`](https://github.com/clubmartech/Skills)). Sem elas, esta skill funciona e só não encaminha:

- [`carrossel`](https://github.com/clubmartech/skill-carrossel)
- [`componentes-visuais-layout`](https://github.com/clubmartech/skill-componentes-visuais-layout)
- [`governanca-e-privacidade`](https://github.com/clubmartech/skill-governanca-e-privacidade)
- [`imagens-de-destaque`](https://github.com/clubmartech/skill-imagens-de-destaque)
- [`infograficos`](https://github.com/clubmartech/skill-infograficos)
- [`redacao-editorial`](https://github.com/clubmartech/skill-redacao-editorial)
- [`roteador-de-skills`](https://github.com/clubmartech/skill-roteador-de-skills)
- [`roteiro-motion-design`](https://github.com/clubmartech/skill-roteiro-motion-design)

---

**Autor:** Dionatha Rodrigues - Club Martech · [clubmartech.com.br](https://clubmartech.com.br) · Licença [MIT](LICENSE): use, adapte e redistribua mantendo o aviso de copyright.
