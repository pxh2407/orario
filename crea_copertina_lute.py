# Copertina 1200x630 per l'anteprima WhatsApp, stile LUTE (stesso disegno di creaCopertina() in gestione/Gestione Orario.html)
import json, sys
from PIL import Image, ImageDraw, ImageFont
d = json.load(open("dati/settimana.json", encoding="utf-8"))
MESI = ["gennaio","febbraio","marzo","aprile","maggio","giugno","luglio","agosto","settembre","ottobre","novembre","dicembre"]
a, b = d["dal"], d["al"]
g1, g2 = int(a[8:]), int(b[8:])
m1, m2 = MESI[int(a[5:7]) - 1], MESI[int(b[5:7]) - 1]
periodo = f"dal {g1} al {g2} {m2} {b[:4]}" if m1 == m2 else f"dal {g1} {m1} al {g2} {m2} {b[:4]}"
n = len([l for l in d["lezioni"] if not l.get("sospesa")])
# riga rossa per i giorni con TUTTE le lezioni sospese (stessa regola di FOGLIO_A4.rigaCopertina, 2026-12-05):
# "Lunedì 7 e martedì 8: lezioni sospese" · "Lezioni sospese tutta la settimana" · niente nelle settimane normali
GIORNI = ["LUNEDÌ", "MARTEDÌ", "MERCOLEDÌ", "GIOVEDÌ", "VENERDÌ"]
lez_di = lambda g: [l for l in d["lezioni"] if l["day"] == g]
fermi = [g for g in GIORNI if len(lez_di(g)) > 1 and all(l.get("sospesa") for l in lez_di(g))]
sospesi = ""
if fermi:
    if len(fermi) == len([g for g in GIORNI if lez_di(g)]):
        sospesi = "Lezioni sospese tutta la settimana"
    else:
        nomi = [f"{g.lower()} {g1 + GIORNI.index(g)}" for g in fermi]
        elenco = nomi[0] if len(nomi) == 1 else ", ".join(nomi[:-1]) + " e " + nomi[-1]
        sospesi = elenco[0].upper() + elenco[1:] + ": lezioni sospese"
VERDE, ORO, CREMA = (20, 74, 61), (184, 134, 59), (251, 249, 244)
S = 1   # 1200x630 come l'orario raccontato: con S = 2 (2400x1260, 180 KB) WhatsApp anche sul cellulare mostrava solo il quadratino
GEORGIA = r"C:\Windows\Fonts\georgiab.ttf"
GELASIO = "/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio[wght].ttf"   # stesse misure di Georgia: per le sessioni cloud, dove Georgia non c'è
def F(s):
    try:
        return ImageFont.truetype(GEORGIA, s * S)
    except OSError:
        f = ImageFont.truetype(GELASIO, s * S); f.set_variation_by_name("Bold"); return f
W, H = 1200 * S, 630 * S
im = Image.new("RGB", (W, H), CREMA); dr = ImageDraw.Draw(im)
dr.rectangle([22 * S, 22 * S, W - 23 * S, H - 23 * S], outline=ORO, width=4 * S)
logo = Image.open("images/logo-lute.png").convert("RGBA")
h = int(logo.height * 420 * S / logo.width); l = logo.resize((420 * S, h), Image.LANCZOS)
im.paste(l, ((W - 420 * S) // 2, 48 * S), l); y = 48 * S + h
dr.rectangle([W // 2 - 90 * S, y + 14 * S, W // 2 + 90 * S, y + 19 * S], fill=ORO)
def c(t, yy, f, col):
    dr.text(((W - dr.textlength(t, font=f)) / 2, yy), t, font=f, fill=col)
c("Orario della settimana", y + 38 * S, F(78), VERDE)
c(periodo.replace(f" {b[:4]}", ""), y + 140 * S, F(70), ORO)
if sospesi:
    p3 = 50
    while dr.textlength(sospesi, font=F(p3)) > W - 120 * S and p3 > 30: p3 -= 2
    c(sospesi, y + 240 * S, F(p3), (185, 28, 28))
# facoltativo: un suffisso per ripubblicare la stessa settimana con un nome nuovo (WhatsApp ricorda le immagini per indirizzo)
# es. "python crea_copertina_lute.py b" -> images/copertina-2026-12-07-b.jpg
suffisso = "-" + sys.argv[1] if len(sys.argv) > 1 else ""
out = f"images/copertina-{a}{suffisso}.jpg"; im.save(out, quality=90); print(out, periodo, n, sospesi)
