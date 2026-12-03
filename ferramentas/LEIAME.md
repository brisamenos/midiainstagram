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

## Reels com FOTOS REAIS (padrão atual, dez/2026)

O Igor pediu: nada de emoji como imagem, fotos reais licenciadas, música de fundo de Natal (Jingle Bells) e poucos efeitos.

1. **Fotos:** Adobe Stock gratuitas (conector Adobe). `asset_search` com `{"pricing":"free","contentType":"Photo"}` →
   `asset_license_and_download_stock(assetId, size "1600")` → `asset_inline_preview(downloadUrl, size 1600, jpegQuality 95)`
   (o arquivo fica salvo em tool-results/mcp-Adobe-blob-*.jpg; copie para `fotos/<nome>.jpg`). Anote o ID da foto.
   As fotos licenciadas NÃO vão para o GitHub (só os vídeos prontos).
2. **Recortes:** `python3 prep_fotos.py fotos` (gera pessoa sem fundo + fundo limpo para o efeito de profundidade).
3. **Roteiro JSON** e `python3 video_foto.py roteiro.json pasta` (use `--previa` para só tirar as prévias).
   - `musica`: `jingle` (Jingle Bells em sinos, `natal.py`) ou uma de `sons/musicas`.
   - Cena: `dur`, `foto`, `pos` (object-position), `modo` (`paralaxe` | `dolly` | `plano`), `tag`, `lead`, `big`, `big2` (piada que bate), `sobre`, `textoTopo`.
   - Extras: `chat` (WhatsApp digitando; `audio:true` para áudio), `bolhas`, `comanda` (`linhas` ou `img`, `carimbo`), `celular` (telas reais do sistema em `telas/`),
     `carregando`, `versus`, `lista`, `numero`, `chips` + `cta`, `logo`, `neve`, `bokeh`, `recorte`.
   - Exemplos: `exemplos-foto/`.
4. Efeitos sonoros: o próprio `video_foto.py` coloca poucos e baixos (whoosh nos cortes, digitando, notificação, carimbo, check, pop no CTA).
   NADA de batida eletrônica por cima (o Igor achou exagero).

### PADRÃO ATUAL (aprovado em 03/12/2026): narrado pela voz "Echo"
- Cada cena ganha `falas: [["narrador", "texto falado", "direção de interpretação"]]` (Papai Noel: `"noel"`). O `video_foto.py` gera a voz com o
  modelo de áudio da OpenAI (`narracao.py`, gpt-audio-1.5, voz echo, atuando como humano), ajusta a duração da cena à fala e faz o texto da tela aparecer junto.
- Chave: `OPENAI_API_KEY` ou /root/.openai_key (NUNCA no repositório). Domínio api.openai.com precisa estar liberado.
- No roteiro: `"efeitos": "digitando"` (sem whoosh/pop; só o som de digitar), `"fundoNarrado": 0.16` (música BEM baixa),
  música CC0 simples (casual-afternoon, happy-adventure, now-thats-automation) — não precisa ser de Natal.
- Vídeo de no máximo 20 a 25 s: 4 ou 5 cenas, falas curtas. Exemplos em `exemplos-narrados/`.

## Artes (feed 1080x1350, story 1080x1920)

`imgs.py` e `imgs2.py` são modelos de memes em formato de post (estilo tweet), carrosséis e stories de pergunta.
Copie a estrutura, escreva o HTML e tire o print com Playwright em 1080 de largura.

## Identidade

- Fontes: Big Shoulders Display 900 (títulos, maiúsculas) e Bricolage Grotesque (texto). Caveat para anotação à mão.
- Cores: creme `#FFF7F1`, tinta `#1B0F2E`, degradê `#FF9A00 → #FF5A1F → #E91E63 → #A21CAF`.
- Logo: `logo-600.png`.
- Chamada padrão: "Comenta EU QUERO".

## Regras

- Foto de pessoa real só se for licenciada (Adobe Stock gratuita, com o ID anotado). Nada de personagem, celebridade ou marca de terceiros.
- Som: efeitos e músicas reais de uso livre (CC0) em `sons/`, mixados por `som2.py` (o `video.py` já usa). Nada de música comercial de terceiros. O Igor achou o som sintetizado antigo/feio: não use mais o `som.py`.
- Nada de política, tragédia ou assunto sensível, mesmo que esteja em alta.
- Não prometer preço, prazo ou recurso que o EstimaFood não tem.
