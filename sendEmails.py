import smtplib
import ssl
import time
import csv
import random
from email.message import EmailMessage
from mailType import mailType
from mailTypeEnglish import mailTypeEnglish

# ------------------------------
# CONFIGURATION
# ------------------------------
GMAIL_ADDRESS = ""
GMAIL_APP_PASSWORD = ""  # 16 caractères
SUBJECT = "Demande de sponsoring – 4h trotti"
ATTACHMENT_PATH = "Dossier-sponsoring-25-26.pdf"
ATTACHMENT_PATH2 = "Dossier-sponsoring-25-26-short.pdf"
ATTACHMENT_PATH3 = "sponsoring-25-26-english.pdf"
CSV_PATH = "contacts.csv"

# ------------------------------
# ENVOI DES EMAILS
# ------------------------------
def send_email(to_name, to_email, attachment_path, language):
    msg = EmailMessage()
    msg["From"] = GMAIL_ADDRESS
    msg["To"] = to_email
    msg["Subject"] = SUBJECT

    # Corps personnalisé
    if language == "fr":
        msg.set_content(mailType.format(name=to_name))
    if language == "en":
        msg.set_content(mailTypeEnglish.format(name=to_name))

    # Ajout de la pièce jointe
    with open(attachment_path, "rb") as f:
        file_data = f.read()
        file_name = attachment_path.split("/")[-1]
    msg.add_attachment(file_data, maintype="application", subtype="pdf", filename=file_name)

    # Envoi via Gmail SMTP
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as smtp:
        smtp.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
        smtp.send_message(msg)

    print(f"Email envoyé à {to_name} <{to_email}>")

# ------------------------------
# BOUCLE ENVOI AVEC DÉLAI
# ------------------------------
with open(CSV_PATH, newline='', encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        name = row["nomEntreprise"]
        email = row["Mail"]
        inge = row["Ingé"].strip().lower()  # pour éviter majuscules/minuscules

        # Choix du PDF selon la colonne 'Ingé'
        language = "fr"
        if inge == "oui":
            attachment = ATTACHMENT_PATH2
        if inge == "en":
            attachment = ATTACHMENT_PATH3
            language = "en"
        else:
            attachment = ATTACHMENT_PATH

        try:
            send_email(name, email, attachment, language)
        except Exception as e:
            print(f"Erreur avec {email}: {e}")

        # Pause anti-spam 4-9 secondes
        sleep_time = random.randint(40, 90)
        print(f"Attente {sleep_time} sec…")
        time.sleep(sleep_time)