# Ferramentas de conteúdo — @igorestimafood

Kit para criar Reels de meme e artes no padrão visual da EstimaFood.

## Reels de meme (vídeo com som)

```
python3 video.py roteiro.json
```

Gera `<nome>-final.mp4` (1080x1920, 30 fps, H.264 + AAC) e prévias `previa-<nome>-<t>.jpg` (uma por cena).
Confira as prévias antes de publicar.

Roteiro (veja `exemplos/`):
- `som`: `normal` | `comedia` | `natal` | `reveillon` (escolhe a música de fundo e os efeitos; ver `sons/LEIAME.md`). Em cena `punch`, `"risada": true` coloca o "tum-dum-tss".
- `cenas`: lista de cenas, cada uma com `tipo`, `dur` (segundos) e `fundo` (`creme`, `escuro`, `natal`, `verde`, `noite`, `grad`)
  - `gancho`: `pre`, `linhas`, `gradDe`, `emoji`, `tam`, `top`
  - `lista`: `titulo`, `itens` [[emoji, texto, subtexto?]], `inicio`, `passo`, `itensTop`, `passoY`
  - `numero`: `rot`, `num`, `desc`, `emoji` (estilo retrospectiva)
  - `punch`: `setup` (frase de preparação), `punch` (linhas da piada), `bate` (segundo em que a piada aparece), `emoji`
  - `cta`: `logo`, `titulo`, `texto`, `botao`
  - `enfeite`: `neve` ou `fogos`
- Emoji nunca dentro de linha com degradê (`gradDe`): use o campo `emoji`.
- Ritmo de leitura: `ritmo.py` aumenta sozinho o tempo de cada cena para dar tempo de ler (o Igor pediu: nada de texto passando rápido). Resultado típico: 20 a 30 s. O gancho continua nos 2 primeiros segundos.
- Frases curtas: no máximo ~8 palavras por item de lista e ~15 no `setup`.

## Artes (feed 1080x1350, story 1080x1920)

`imgs.py` e `imgs2.py` são modelos de memes em formato de post (estilo tweet), carrosséis e stories de pergunta.
Copie a estrutura, escreva o HTML e tire o print com Playwright em 1080 de largura.

## Identidade

- Fontes: Big Shoulders Display 900 (títulos, maiúsculas) e Bricolage Grotesque (texto). Caveat para anotação à mão.
- Cores: creme `#FFF7F1`, tinta `#1B0F2E`, degradê `#FF9A00 → #FF5A1F → #E91E63 → #A21CAF`.
- Logo: `logo-600.png`.
- Chamada padrão: "Comenta EU QUERO".

## Regras

- Nada de foto de pessoa real, personagem ou marca de terceiros. Use o bordão/formato do meme com arte própria.
- Som: efeitos e músicas reais de uso livre (CC0) em `sons/`, mixados por `som2.py` (o `video.py` já usa). Nada de música comercial de terceiros. O Igor achou o som sintetizado antigo/feio: não use mais o `som.py`.
- Nada de política, tragédia ou assunto sensível, mesmo que esteja em alta.
- Não prometer preço, prazo ou recurso que o EstimaFood não tem.
