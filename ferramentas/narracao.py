# Narração humana com o modelo de áudio da OpenAI (gpt-audio-1.5), padrão aprovado pelo Igor: voz "shimmer" atuando cada frase.
# A chave fica em /root/.openai_key ou OPENAI_API_KEY (nunca no repositório). Áudios ficam em cache por texto+voz+direção.
import os, json, base64, hashlib, re, subprocess, urllib.request, unicodedata
from voz import chave
MODELO = os.environ.get('AUDIO_MODEL', 'gpt-audio-1.5')
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache-voz')
VOZES = {
 'narradora': ('shimmer', 'Você é uma dubladora brasileira nativa, de São Paulo, gravando a narração de um Reels de humor para donos de delivery. '
   'Soe 100% humana: fale de forma natural e conversada, como uma amiga contando uma história engraçada, nunca como locutora robótica. '
   'Ritmo ágil de Reels: fala natural e um pouco acelerada, pausas CURTAS (nunca mais de meio segundo). Respire naturalmente, varie bastante a entonação, sorria na voz e, só quando a frase for engraçada, uma risadinha bem curta. '
   'Pode usar sons não verbais (suspiro, risadinha, "hum"), mas NÃO acrescente nenhuma palavra. Português do Brasil, sotaque neutro. '
   'Leia EXATAMENTE o texto do usuário, palavra por palavra. A direção de interpretação vem entre colchetes e NÃO deve ser lida.'),
 'narrador': ('echo', 'Você é um dublador brasileiro nativo, de São Paulo, gravando a narração de um Reels de humor para donos de delivery. '
   'Soe 100% humano: fale como um amigo contando uma história engraçada, nunca como locutor robótico. Ritmo ágil de Reels: fala natural e um pouco acelerada, '
   'pausas CURTAS (nunca mais de meio segundo). Varie a entonação, sorria na voz e, só quando for engraçado, uma risadinha bem curta. '
   'Pode usar sons não verbais (suspiro, risadinha), mas NÃO acrescente nenhuma palavra. Português do Brasil, sotaque neutro. '
   'Leia EXATAMENTE o texto do usuário, palavra por palavra. A direção de interpretação vem entre colchetes e NÃO deve ser lida.'),
 'noel': ('cedar', 'Você é um dublador brasileiro fazendo a voz do Papai Noel num Reels de humor. Voz grave de senhor idoso, calorosa e bem-humorada, '
   'fala pausada, como um avô dando um puxão de orelha carinhoso. Português do Brasil. '
   'Leia EXATAMENTE o texto do usuário, sem acrescentar frases. A direção entre colchetes NÃO deve ser lida.'),
}
def _norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9 ]+', ' ', s).split()
def gerar(texto, voz='narradora', direcao='', tentativas=3):
    os.makedirs(CACHE, exist_ok=True)
    nome_voz, sistema = VOZES[voz]
    h = hashlib.sha1(f'{MODELO}|{nome_voz}|{sistema}|{direcao}|{texto}'.encode()).hexdigest()[:16]
    final = os.path.join(CACHE, h + '.wav')
    if os.path.exists(final): return final
    for _ in range(tentativas):
        msgs = [{'role': 'system', 'content': sistema}, {'role': 'user', 'content': (f'[{direcao}]\n' if direcao else '') + texto}]
        corpo = {'model': MODELO, 'modalities': ['text', 'audio'], 'audio': {'voice': nome_voz, 'format': 'wav'}, 'messages': msgs}
        req = urllib.request.Request('https://api.openai.com/v1/chat/completions', data=json.dumps(corpo).encode(),
                                     headers={'Authorization': 'Bearer ' + chave(), 'Content-Type': 'application/json'})
        res = json.loads(urllib.request.urlopen(req, timeout=180).read()); a = res['choices'][0]['message']['audio']
        tr = re.sub(r'\[[^\]]*\]', ' ', a.get('transcript', ''))
        esperado, dito = _norm(texto), [w for w in _norm(tr) if w not in ('ho', 'hum', 'ah', 'ai')]
        extra = len([w for w in dito if w not in esperado]); falta = len([w for w in esperado if w not in dito])
        cru = final + '.cru.wav'; open(cru, 'wb').write(base64.b64decode(a['data']))
        longo = duracao(cru) > len(texto) / 7.0 + 1.6   # muito mais longo que o texto: improvisou ou arrastou demais
        if extra <= (2 if voz == 'noel' else 1) and falta <= 1 and not longo: break   # Papai Noel pode soltar um "ho ho ho"; nada de improvisar frase
    tmp = final + '.tmp.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', cru, '-af',
        'silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.32:stop_threshold=-42dB,'
        'areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', '-ar', '44100', '-ac', '2', tmp], check=True)
    cps = len(re.sub(r'\s+', ' ', texto)) / max(0.5, duracao(tmp))       # caracteres por segundo
    tempo = min(1.15, max(1.0, 14.0 / cps)) if voz != 'noel' else 1.0  # fala lenta demais: acelera um pouco, sem mudar o tom
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', f'atempo={tempo:.3f},highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80:makeup=2',
                    '-ar', '44100', '-ac', '2', final], check=True)
    os.remove(cru); os.remove(tmp); return final
def duracao(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
