# Prepara fotos para o efeito 2.5D: para cada foto.jpg gera
#   recortes/<nome>-full.png  (pessoa/objeto sem fundo, mesmo tamanho da foto)
#   recortes/<nome>-fundo.jpg (foto sem a pessoa, preenchida — vai desfocada atrás)
# Uso: python3 prep_fotos.py pasta_das_fotos
import sys, os, glob, numpy as np, cv2
from PIL import Image
from rembg import remove, new_session
pasta = sys.argv[1]; out = os.path.join(pasta, 'recortes'); os.makedirs(out, exist_ok=True)
s = new_session('u2net')
for f in sorted(glob.glob(os.path.join(pasta, '*.jpg'))):
    nome = os.path.splitext(os.path.basename(f))[0]
    if os.path.exists(os.path.join(out, nome + '-fundo.jpg')): continue
    im = Image.open(f).convert('RGB'); o = remove(im, session=s); o.save(os.path.join(out, nome + '-full.png'))
    a = np.array(o)[:, :, 3]; m = (a > 30).astype(np.uint8) * 255; m = cv2.dilate(m, np.ones((25, 25), np.uint8))
    src = np.array(im)[:, :, ::-1]; h, w = m.shape; k = 4
    fill = cv2.inpaint(cv2.resize(src, (w // k, h // k)), cv2.resize(m, (w // k, h // k)), 9, cv2.INPAINT_TELEA)
    fill = cv2.resize(fill, (w, h)); res = np.where(m[:, :, None] > 0, fill, src)
    cv2.imwrite(os.path.join(out, nome + '-fundo.jpg'), cv2.GaussianBlur(res, (0, 0), 2)); print('ok', nome)
