# Narração com as vozes da OpenAI (gpt-4o-mini-tts). A chave fica em /root/.openai_key ou na variável OPENAI_API_KEY (nunca no repositório).
#   from voz import falar
#   falar('Texto', 'marin', 'saida.wav', estilo='...')
import os, json, urllib.request
MODELO = os.environ.get('TTS_MODEL', 'gpt-4o-mini-tts')
ESTILO_PADRAO = ('Locutora brasileira de propaganda, português do Brasil com sotaque neutro. Voz carismática, alegre e sorridente, '
                 'ritmo animado mas claro, como num Reels de Instagram de humor. Dê ênfase nas palavras de impacto e faça pausas curtas nas reticências.')
def chave():
    k = os.environ.get('OPENAI_API_KEY')
    if not k and os.path.exists('/root/.openai_key'): k = open('/root/.openai_key').read().strip()
    if not k: raise SystemExit('Falta a chave da OpenAI (OPENAI_API_KEY)')
    return k
def falar(texto, voz, saida, estilo=None, velocidade=1.0):
    corpo = {'model': MODELO, 'voice': voz, 'input': texto, 'instructions': estilo or ESTILO_PADRAO, 'response_format': 'wav', 'speed': velocidade}
    req = urllib.request.Request('https://api.openai.com/v1/audio/speech', data=json.dumps(corpo).encode(), method='POST',
                                 headers={'Authorization': 'Bearer ' + chave(), 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=120) as r: open(saida, 'wb').write(r.read())
    return saida
