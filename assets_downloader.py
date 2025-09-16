# assets_downloader.py  (COMBINADO)
# - Descarga logos del stack (SVG desde Devicon).
# - Descarga logos de universidades y los convierte a PNG con transparencia.
#   Requiere Pillow. Si no está disponible, se salta esa parte y conserva placeholders.

import io
import pathlib
import urllib.request

# --- Intento de importar Pillow (opcional para la parte de universidades) ---
try:
    from PIL import Image
    HAS_PIL = True
except Exception:
    HAS_PIL = False

DEST = pathlib.Path(__file__).parent / "static" / "images" / "logos"
DEST.mkdir(parents=True, exist_ok=True)

# -------------------- Logos Devicon (SVG) --------------------
LOGOS = {
    "python.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg",
    "flask.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/flask/flask-original.svg",
    "dotnet.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/dot-net/dot-net-original-wordmark.svg",
    "angular.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/angularjs/angularjs-original.svg",
    "typescript.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/typescript/typescript-original.svg",
    "bootstrap.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/bootstrap/bootstrap-original.svg",
    "mysql.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/mysql/mysql-original.svg",
    "postgresql.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/postgresql/postgresql-original.svg",
    "aws.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/amazonwebservices/amazonwebservices-original.svg",
    "git.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/git/git-original.svg",
    "java.svg": "https://raw.githubusercontent.com/devicons/devicon/master/icons/java/java-original.svg",
    # No devicons (se usarán placeholders locales si existen)
    "uml.svg": None,
    "engageone.svg": None,
    "primefaces.svg": None,
    "richfaces.svg": None,
}

print("==> Descargando logos Devicon (SVG)")
for name, url in LOGOS.items():
    try:
        if url is None:
            print("  - Saltando", name, "(placeholder local)")
            continue
        print("  -", name)
        urllib.request.urlretrieve(url, DEST / name)
    except Exception as e:
        print("  ! No se pudo descargar", name, "->", e)

# -------------------- Logos Universidades (a PNG transparente) --------------------
SOURCES = {
    "unilibre": "https://www.unilibre.edu.co/wp-content/uploads/2024/09/fc1633dd-2cc5-4b8b-8f4a-f7a260fc4160.webp",
    "uaq": "https://labmex.documenta.org.mx/wp-content/uploads/2023/11/universidad-queretaro-escudo.png",
}

def to_transparent_png(data: bytes, outfile: pathlib.Path, white_thresh=240, target_h=56):
    """Convierte imagen a PNG con fondo blanco ~transparente y redimensiona a alto target_h."""
    im = Image.open(io.BytesIO(data)).convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if r >= white_thresh and g >= white_thresh and b >= white_thresh:
                px[x, y] = (r, g, b, 0)
    ratio = target_h / h
    im = im.resize((int(w * ratio), target_h), Image.LANCZOS)
    im.save(outfile)

print("==> Descargando logos de Universidades (PNG transparente)")
if not HAS_PIL:
    print("  ! Pillow no está instalado. Omite conversión a PNG transparente.")
    print("    Instala con:  pip install pillow")
else:
    for key, url in SOURCES.items():
        try:
            print("  -", key, "->", url)
            with urllib.request.urlopen(url) as resp:
                data = resp.read()
            out = DEST / f"{key}.png"
            to_transparent_png(data, out)
            print("    OK:", out.name)
        except Exception as e:
            print("  ! ERROR con", key, ":", e)

print("==> Listo. Logos en:", DEST)
