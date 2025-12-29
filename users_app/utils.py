import os
import qrcode
from PIL import Image, ImageDraw, ImageFont, ImageOps
from django.conf import settings
from django.core.files import File

def generate_member_qr(user, is_dirigeant=False):
    profile_url = f"https:www.unikin.ac.cd"
    qr = qrcode.QRCode(version=1, box_size=10, border=0)
    qr.add_data(profile_url)
    qr.make(fit=True)
    fill = "#FFD700" if is_dirigeant else "#001F3F"
    back = "#001F3F" if is_dirigeant else "#FFFFFF"
    return qr.make_image(fill_color=fill, back_color=back).convert('RGBA')

def generer_carte_membre_pdf(user):
    is_dirigeant = getattr(user, 'is_dirigeant', False)
    template_name = 'template_carte_blue.png' if is_dirigeant else 'template_carte.png'
    template_path = os.path.join(settings.BASE_DIR, 'statics', 'img', template_name)
    
    if not os.path.exists(template_path): return None

    card = Image.open(template_path).convert('RGBA')
    W, H = card.size
    draw = ImageDraw.Draw(card)
    main_c = "white" if is_dirigeant else "#001F3F"
    accent = "#FFD700" if is_dirigeant else "#0056b3"

    try:
        f_val = ImageFont.truetype("arialbd.ttf", 60)
        f_lab = ImageFont.truetype("arial.ttf", 30)
        f_mat = ImageFont.truetype("arialbd.ttf", 70)
    except:
        f_val = f_lab = f_mat = ImageFont.load_default()

    if user.photo:
        size = (380, 380)
        mask = Image.new('L', size, 0)
        ImageDraw.Draw(mask).ellipse((0, 0) + size, fill=255)
        photo = ImageOps.fit(Image.open(user.photo.path).convert('RGBA'), size)
        photo.putalpha(mask)
        card.paste(photo, (580, (H//2)-190), photo)
        draw.ellipse((575, (H//2)-195, 965, (H//2)+195), outline=accent, width=8)

    y, x = 180, 80
    data = [("NOM", user.last_name.upper()), ("POSTNOM", user.postnom.upper()), 
            ("PRENOM", user.first_name), ("PROMOTION", user.promotion)]
    for lab, val in data:
        draw.text((x, y), lab, fill=accent, font=f_lab)
        draw.text((x, y + 35), val, fill=main_c, font=f_val)
        y += 100

    draw.text((x, H - 120), f"MATRICULE : {user.matricule}", fill=accent, font=f_mat)
    qr = generate_member_qr(user, is_dirigeant).resize((180, 180))
    card.paste(qr, (W - 220, H - 220), qr)

    out = os.path.join(settings.MEDIA_ROOT, 'cartes')
    if not os.path.exists(out): os.makedirs(out)
    p = os.path.join(out, f"card_{user.matricule}.pdf")
    card.convert('RGB').save(p, "PDF", resolution=300.0, quality=95)
    
    with open(p, 'rb') as f:
        user.member_card.save(f"card_{user.matricule}.pdf", File(f), save=True)
    return p