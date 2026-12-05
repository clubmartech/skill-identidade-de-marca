# Contexto do projeto — campos que esta skill usa

Esta skill se adapta ao seu negócio pelo `CONTEXTO-DO-PROJETO.md` (ou o caminho em `CONTEXTO_PROJETO`) e pelo `marca.json` (`MARCA_CONFIG`). Método em [`construir-identidade.md`](construir-identidade.md); modelo do guia em [`guia-de-marca.modelo.md`](guia-de-marca.modelo.md).

| Campo | Para que serve | Exemplo neutro | Obrigatório? |
|---|---|---|---|
| `marca.nome` | Nome em assinatura, logo em texto de reserva | Empresa Exemplo | sim |
| `marca.site` | Endereço citado em assinatura e CTA | https://exemplo.com | recomendado |
| `marca.descricao` | Base do posicionamento em uma frase | clínica odontológica para famílias | sim para construir |
| `marca.tom_de_voz` | Ponto de partida da voz | direto e próximo; técnico e sóbrio | sim para escrever |
| `marca.palavras_evitar` | Vocabulário proibido | "barato", "milagre" | opcional |
| `marca.config_visual` | Caminho do `marca.json` | `./marca.json` | sim para aplicar |
| `mercado.idioma` | Idioma e tratamento do leitor | es-MX, pt-PT, en-US | sim |
| `mercado.paises` | Cultura de cor e linguagem, regras locais | México; Portugal | recomendado |
| `mercado.segmento` | Referência de setor para diferenciar de concorrentes | saúde, SaaS B2B, varejo | recomendado |
| `mercado.modelo` | B2B, B2C ou B2B2C: tom e prova esperados | B2B | recomendado |
| `publico.principal` | Persona-base | gerentes de loja com 5 a 20 funcionários | sim para personas |
| `publico.dores` | Dores nas palavras do cliente | "não sei o que dá lucro" | sim para personas |
| `oferta.produtos` | O que a identidade precisa cobrir (linhas, submarcas) | plano mensal; curso | recomendado |
| `operacao.aprovacao` | Quem aprova a identidade e as peças | a sócia de marketing | sim |
| `operacao.repositorio_ativos` | Onde estão logos, fontes e fotos (`ATIVOS_DIR`) | `./ativos` | recomendado |

## Sem o campo

- **Sem `marca.json`**: modo **Construir**. Pergunte o mínimo (o que faz, para quem, o que já existe de logo/cor), proponha e valide com `scripts/validar_marca.py`. Enquanto não houver, as outras skills usam a paleta neutra embutida.
- **Sem `marca.tom_de_voz`**: derive uma proposta das três referências que o usuário admira e dos textos existentes; marque como hipótese até aprovação.
- **Sem `operacao.aprovacao`**: pergunte quem aprova; não grave a identidade como vigente sem isso.
- **Sem `publico.*`**: não escreva personas; peça duas conversas ou dados reais (CRM, atendimento) e marque o resto como hipótese.

## Interpretação de cores solicitadas

Sempre que o usuário mencionar uma cor, considere primeiro a paleta da marca (`marca.json`) ou suas complementares; consulte os valores exatos antes de escolher um hexadecimal. Quando a cor não existir nesses registros, considere a imagem em criação e adapte o tom ao contexto, material, luz, contraste e relação com a paleta; registre essa adaptação como **escolha da peça**, sem transformá-la em nova cor da marca. Não repinte logos oficiais ou capturas documentais para obedecer à paleta.

Quando o usuário pedir outras cores ou cores complementares, substitua a cor primária nos elementos que a recebiam (linhas, contornos, títulos, nós, destaques, grafismos e efeitos) pela cor escolhida da paleta. Preserve os fundos e a composição previstos; o pedido não autoriza preencher o slide ou a cena de cor. Fundo colorido exige pedido explícito de fundo colorido. Confira o contraste do acento substituto. Logo oficial e cores nativas dos emojis permanecem preservados.
