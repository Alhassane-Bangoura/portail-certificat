import os
import uuid
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import landscape, A4
from PIL import Image

# Dimensions A4 Paysage en points (1 point = 1/72 pouce)
A4_WIDTH, A4_HEIGHT = landscape(A4)

# ==========================================
# CONFIGURATION DU CERTIFICAT
# ==========================================
# Ces paramètres ont été déterminés par l'analyse visuelle du certificat original
# pour correspondre exactement à l'emplacement du nom "Lancinet Kaba".

# Position verticale du nom (en pourcentage en partant du bas)
Y_POSITION_PERCENT = 0.49

# Taille de police de base (ajustée pour reproduire la taille du modèle)
BASE_FONT_SIZE = 75

# Marge horizontale maximale pour le nom (80% de la largeur du document)
MAX_TEXT_WIDTH_PERCENT = 0.80

# Couleur du texte (Hex/RGB). Sur le modèle, c'est un noir très légèrement adouci.
TEXT_COLOR = (0.15, 0.15, 0.15) # Gris très foncé

def generate_certificate(participant_name: str) -> str:
    """
    Génère un certificat A4 Haute Résolution en PDF.
    - Utilise le modèle fourni.
    - Adapte automatiquement la taille du texte pour les noms longs.
    - Centre parfaitement le texte.
    """
    # Formatage du nom pour les polices cursives (Ex: ALHASSANE -> Alhassane)
    # Les polices cursives s'affichent mal si tout est en majuscule.
    participant_name = participant_name.title()
    
    # Chemins des fichiers
    template_path = os.path.join('static', 'certificate_template.png')
    if not os.path.exists(template_path):
        template_path = os.path.join('static', 'certificate_template.jpg')
    if not os.path.exists(template_path):
        template_path = os.path.join('static', 'certificate_template.pdf')
        
    font_path = os.path.join('static', 'fonts', 'certificate_font.ttf')
    
    # Vérification de l'existence du modèle
    if not os.path.exists(template_path):
        raise FileNotFoundError(
            "Le document modèle est introuvable. "
            "Veuillez le placer dans 'static/' sous le nom 'certificate_template.png' ou '.jpg'."
        )

    # Création du dossier de sortie si nécessaire
    os.makedirs('generated', exist_ok=True)
    filename = f"certificat_{uuid.uuid4().hex[:8]}.pdf"
    output_path = os.path.join('generated', filename)
    
    # Préparation du document PDF (Format A4 strict)
    c = canvas.Canvas(output_path, pagesize=(A4_WIDTH, A4_HEIGHT))
    
    # Dessiner l'image de fond (remplit tout le format A4)
    c.drawImage(template_path, 0, 0, width=A4_WIDTH, height=A4_HEIGHT)
    
    # ---------------------------------------------------------
    # EFFACER L'ANCIEN NOM ("Lancinet Kaba")
    # ---------------------------------------------------------
    # On dessine un rectangle blanc par-dessus l'ancien nom pour le cacher.
    # On évite de toucher le texte au-dessus et la ligne jaune en-dessous.
    c.setFillColorRGB(1, 1, 1) # Blanc pur
    c.setStrokeColorRGB(1, 1, 1) # Bordure blanche
    # (x, y, width, height)
    # y=0.42 (au-dessus du paragraphe), height=0.145 (jusqu'en dessous de NOUS CERTIFIONS)
    c.rect(A4_WIDTH * 0.1, A4_HEIGHT * 0.42, A4_WIDTH * 0.8, A4_HEIGHT * 0.145, fill=1, stroke=1)
    
    # ---------------------------------------------------------
    # REDESSINER LA LIGNE JAUNE
    # ---------------------------------------------------------
    # La ligne jaune originale a été effacée par le rectangle blanc.
    # On la redessine à sa position exacte (42.3% du bas) avec sa couleur et largeur d'origine.
    c.setStrokeColorRGB(212/255, 215/255, 102/255) # Jaune clair
    c.setLineWidth(1.5)
    line_y = A4_HEIGHT * 0.423
    line_width = A4_WIDTH * 0.632
    line_start_x = (A4_WIDTH - line_width) / 2
    c.line(line_start_x, line_y, line_start_x + line_width, line_y)
    
    # Configuration de la police
    font_name = "Helvetica-Oblique" # Police par défaut style italique/cursif
    if os.path.exists(font_path):
        font_name = "CustomCursiveFont"
        pdfmetrics.registerFont(TTFont(font_name, font_path))
    
    # ---------------------------------------------------------
    # GESTION INTELLIGENTE DE LA TAILLE DU TEXTE (Noms longs)
    # ---------------------------------------------------------
    current_font_size = BASE_FONT_SIZE
    max_width = A4_WIDTH * MAX_TEXT_WIDTH_PERCENT
    
    # Mesurer la largeur du texte avec la police actuelle
    text_width = pdfmetrics.stringWidth(participant_name, font_name, current_font_size)
    
    # Si le nom est trop long, on réduit proportionnellement la taille de la police
    if text_width > max_width:
        current_font_size = current_font_size * (max_width / text_width)
        
    c.setFont(font_name, current_font_size)
    c.setFillColorRGB(*TEXT_COLOR)
    
    # ---------------------------------------------------------
    # POSITIONNEMENT ET DESSIN DU TEXTE
    # ---------------------------------------------------------
    # Centrage horizontal absolu
    x_pos = A4_WIDTH / 2.0
    
    # Position verticale
    y_pos = A4_HEIGHT * Y_POSITION_PERCENT
    
    # Ajustement fin de la ligne de base en fonction de la taille de police
    visual_y_pos = y_pos - (current_font_size * 0.25)
    
    # Dessiner le nom
    c.drawCentredString(x_pos, visual_y_pos, participant_name)
    
    # Sauvegarde finale du PDF
    c.save()
    
    return output_path
