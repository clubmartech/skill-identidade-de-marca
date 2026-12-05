---
name: identidade-de-marca
description: >-
  Construir e aplicar a identidade de qualquer marca: cores, tipografia, logo, voz, personas,
  autoria (institucional × pessoal), mascote e regras de uso, com resultado em marca.json + guia
  de marca. Use para "criar a identidade", "cores da marca", "logo", "fonte", "tom de voz",
  "brand book", "isso está na marca?", "tagline", "personas", "meme/humor", "auditoria de marca",
  "marca pessoal", "endosso", "naming". NÃO use para texto de site (`redacao-editorial`),
  auditoria de texto (agente revisor) nem para peças que já embutem a marca (`infograficos`,
  `carrossel`, `imagens-de-destaque`).
license: MIT
metadata:
  author: "Dionatha Rodrigues - Club Martech"
---

<!-- INTERFACE:BEGIN -->
## Interface de entrada e passagem

Consulte [o contrato desta skill](references/interface.md) quando precisar escolher contexto, formato ou encaminhar o resultado. Ele define entrada, saída, limites e relações; o método específico continua abaixo.
<!-- INTERFACE:END -->

## Antes de começar: contexto do projeto

Esta skill se adapta ao seu negócio pelo arquivo de contexto do projeto (`CONTEXTO-DO-PROJETO.md` na raiz do projeto, ou o caminho em `CONTEXTO_PROJETO`) e pelo `marca.json` (caminho em `MARCA_CONFIG`; padrão `$PROJETO_RAIZ/marca.json`). Campos que ela usa: `marca.nome`, `marca.site`, `marca.descricao`, `marca.tom_de_voz`, `marca.palavras_evitar`, `marca.config_visual`, `mercado.idioma`, `mercado.segmento`, `mercado.modelo`, `publico.principal`, `publico.dores`, `oferta.produtos`, `operacao.aprovacao`. Se o arquivo não existir ou faltar um campo necessário, pergunte ao usuário só o que faltar para a tarefa atual e ofereça gravar no arquivo (modelo em `references/contexto-do-projeto.md`). Nunca invente valores.

# Identidade de marca — construir uma vez, aplicar sempre

A identidade vive em **arquivos-fonte** do projeto: o `marca.json` (valores visuais que os scripts leem) e o **guia de marca** (voz, regras, onde estão os ativos). Esta skill tem dois modos:

- **Construir**: o projeto ainda não tem identidade, ou ela está só na cabeça de alguém. O resultado é um `marca.json` + um guia de marca preenchidos e aprovados pelo responsável. Método em [`references/construir-identidade.md`](references/construir-identidade.md).
- **Aplicar e decidir**: a identidade existe. Consultar um valor (um hex, um tamanho) vai direto ao `marca.json`; **decidir** de marca ("isso está na marca?") é aqui: dizer **quais valores nunca mudam**, **onde abrir** o resto e **qual fonte vence** quando discordam.

Se `marca.json` e guia não existem, comece por **Construir**; não improvise cores e fontes em cada peça.

## Como usar os valores fixos

Não derive, use como estão: cor primária e variações (clara, escura, gradiente se houver), fundos permitidos, acentos (variedade; substituem a primária nos elementos conforme o pedido, preservando os fundos), família tipográfica base com seus pesos e eventual exceção aprovada, CTA (cor, texto, raio), tag/pill, tagline, mascote, handle. Os valores exatos ficam no `marca.json` e no guia de marca; o formato do `marca.json` está em [`references/construir-identidade.md`](references/construir-identidade.md#4-formato-do-marcajson) e o campo de cada valor, em [`references/contexto-do-projeto.md`](references/contexto-do-projeto.md).

Para conferir um `marca.json` (formato, hex válidos, contraste texto × fundo, logo existente), rode `python3 scripts/validar_marca.py <caminho do marca.json>`.

## Precedência quando as fontes discordam

Ordem de partida, ajustável no seu guia de marca:

1. **Decisão explícita e mais recente do responsável pela marca**, registrada (com data e quem decidiu).
2. **Guia de marca** (linguagem, grafia, arquitetura, voz assinada).
3. **`marca.json`** e os arquivos de ativos (logo, fontes, ícones).
4. Dossiê de marca e de personas: evidência histórica; não revoga decisão atual.
5. Implementações (site, templates, apresentações): são derivadas, nunca autoridade acima de decisão recente. Quando discordam do guia, aponte a divergência e proponha a correção; não "conserte" a fonte pelo derivado.

Plataforma de marca anterior permanece histórica. Em conflito, cite os dois lados, a data de cada um e proponha; não altere decisões aprovadas como efeito colateral de uma peça.

## Solicitações de cor

Quando o usuário nomear uma cor, interprete-a pela paleta da marca ou suas complementares. Se ela não existir, adapte o tom ao contexto da imagem em criação, sem redefinir a identidade. Consulte a regra completa em [contexto do projeto](references/contexto-do-projeto.md#interpretação-de-cores-solicitadas).

## Voz — como a marca fala

A voz sai de `marca.tom_de_voz` e do guia. Defina e aplique cinco decisões, sempre por escrito:

- **Tratamento**: como se dirige ao leitor (tu, você, usted, vous, "o senhor"), conforme país e público. Mantenha um só.
- **Personalidade em três adjetivos** com um limite para cada ("direto, mas nunca ríspido").
- **Capitalização** de títulos, frases e rótulos, e regra de emoji e de pontuação (por exemplo, "sem travessão como muleta").
- **Recursos retóricos que a marca usa** (escolha poucos): padrão da negação ("não é pra quem…"), abertura com analogia concreta do mundo físico antes de definir o conceito, pergunta direta, dado antes da opinião.
- **Posicionamento em uma frase**: toda copy responde a ele.

**Adapte a fala para a escrita**: se o conteúdo vem de aula, vídeo ou áudio, preserve o raciocínio e a naturalidade, mas revise repetições, bordões e vícios de linguagem. Texto institucional pode ser direto e casual; siga a regra do canal e da marca. Humor é ferramenta, não tom de base: entra onde a referência de humor permite ([`references/humor-e-memes.md`](references/humor-e-memes.md)), bate na prática e nunca na pessoa.

## Presença humana e autoria

Defina, por escrito, **quem fala em cada tipo de peça**: a marca (assinatura institucional com logo) ou uma pessoa (fundador, especialista, porta-voz: assina opinião e experiência reais com nome e handle). A assinatura e a autoria determinam quem fala; a presença de um rosto não torna a peça automaticamente pessoal. Registre também a política de imagem: fotografia real ou ilustração como base, uso de imagem de pessoas, e quando um mascote ou personagem entra (para conectar temas complexos e trazer leveza, sem tirar o protagonismo de gráficos, dados e evidências; o ícone ou logo mantém a função de assinatura).

Se o projeto tem **um só universo** (só a marca), ignore a distinção. Se tem dois (por exemplo, empresa e fundador), cada um tem seus valores de assinatura, tom e acidez; não misture.

## Personas

Copy sem persona é copy para ninguém. Antes de escrever para uma, **abra o dossiê** (um documento por persona, no guia de marca ou na pasta do projeto) — não reconstrua a persona de memória. Se não existe, construa com o modelo do guia ([`references/guia-de-marca.modelo.md`](references/guia-de-marca.modelo.md), seção Personas): situação, objetivo, dor com as palavras do próprio cliente, objeção, onde busca informação, o que já tentou. Persona sem evidência (entrevista, dado de CRM, conversa de venda) é **hipótese**: marque como tal.

## O que nunca fazer

Cada marca tem sua lista (campo "Nunca" do guia). Lista de partida, para ajustar: fundo cinza genérico e imagem de banco "tech stock" quando a marca não os usa · família tipográfica fora da base e da exceção aprovada · emoji usado como decoração sem função, headline em caixa alta, tratamento diferente do definido · atribuir à pessoa que assina uma opinião que ela não deu; inventar número, data ou fonte · imagem de pessoa real sem autorização · alterar logo (recolorir, esticar, recortar). Ao embutir imagem em HTML: base64 via script, nunca caminho relativo.

## Estruturas e posição de publicação

Antes de compor, consultar [estruturas e formatos por posição](../componentes-visuais-layout/references/estruturas-e-posicionamentos.md) e seu JSON de configurações. Blog horizontal, Stories, feed, carrossel, LinkedIn, banners e popup têm palcos e densidades próprios. Recompor, sem esticar o arquivo de outro canal. Texto dos cards sempre centralizado verticalmente. Emojis substituem ícones ilustrativos quando todos têm equivalentes; conectores e logo permanecem vetoriais. Outras cores da paleta substituem a primária nos elementos e efeitos; preservar os fundos previstos, contraste, identidade e prova renderizada.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| criar a identidade do zero ou revisar a existente: passos, formato do `marca.json`, critérios de cada decisão | [`references/construir-identidade.md`](references/construir-identidade.md) |
| modelo do guia de marca (voz, regras, ativos, personas) para preencher | [`references/guia-de-marca.modelo.md`](references/guia-de-marca.modelo.md) |
| campos do negócio que esta skill usa, regra de cores solicitadas, comportamento sem o campo | [`references/contexto-do-projeto.md`](references/contexto-do-projeto.md) |
| meme, humor, peça provocativa — onde cabe, escala de acidez, formatos, teste antes de publicar | [`references/humor-e-memes.md`](references/humor-e-memes.md) |
| auditar marca ou marca pessoal, decidir endosso e autoria, avaliar ou criar nome, provar posicionamento e medir percepção | [`references/estrategia-de-marca.md`](references/estrategia-de-marca.md) |

## Consistência e autoria no trabalho

Separar invariantes aprovados (promessa, fatos, voz e sinais visuais) de adaptações por canal. Revisar reconhecimento e coerência entre peças, sem impor composição idêntica. Comunicação humanizada precisa de situações e escolhas específicas; informalidade não prova confiança ou vínculo emocional. Exemplos de outras marcas servem à análise, sem autorizar cópia ou mudança de identidade. Aspiração e pertencimento são hipóteses até haver evidência do público.

## Conecta com

| Quando o trabalho for… | Vá para |
| --- | --- |
| Texto do site | [`redacao-editorial`](../redacao-editorial/SKILL.md) |
| Peça única / multi-slide / capa | [`infograficos`](../infograficos/SKILL.md) · [`carrossel`](../carrossel/SKILL.md) · [`imagens-de-destaque`](../imagens-de-destaque/SKILL.md) |
| Uso de imagem de pessoa | [`governanca-e-privacidade`](../governanca-e-privacidade/SKILL.md) |
| Tipografia, cor e layout de interface bem aplicados | skills de interface — a marca vence sempre |

## Guard-rails

Consultar e decidir: livre. Publicar qualquer peça em nome da marca: pergunte uma vez antes (ou siga `operacao.aprovacao`). Criar ou alterar a identidade vigente: só com aprovação do responsável pela marca.

## Consulta aprofundada

Missão, visão, público e personalidade aprovados vivem no guia de marca; propostas de execução continuam identificadas como tais. Documentação não comprova aprovação, implantação ou publicação. Consulte a fonte responsável, sem elevar uma implementação antiga acima da decisão vigente.
