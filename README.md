Démarche pour utiliser le script

1) Avoir une adresse mail google (sinon ya aussi moyen mais la démarche sera différente, gl)

2) Vérifier qu'on a l'A2F activée, et si non, l'activer (aussi vérif qu'on est connecté avec l'adresse mail qu'on veut utiliser pour send les mails)
https://myaccount.google.com/signinoptions/twosv

3) Créer un mdp d'application là https://myaccount.google.com/apppasswords, l'appeler comme on veut (par exemple 4h trotti jsp moi)

4) Le mettre dans le script à la ligne 13 `GMAIL_APP_PASSWORD = ""  # 16 caractères` et aussi remplir la ligne 12

5) Faire un csv "contacts.csv" comme le exempleContacts.csv (d'abord tester le script avec une adresse mail perso pour voir si ça marche avant de balancer à 100 entreprise un mail peté).

6) Exécuter le script, si il vous dit qu'il trouve pas une lib juste installez là si vous êtes des grands, sinon demandez moi

Informations globales :

- La colonne Ingé booléenne dans le csv c'est pour envoyer le bon dossier de sponsoring dans le mail. Update : en mettant "en" dans cette colonne ça envoie le dossier et le mail en anglais

- Evitez d'envoyer + de 50 mails par jour, et si possible augmentez le temps d'intervalles entre l'envoi des mails pour éviter de vous faire flag votre adresse mail comme spam.

Faites gaffe à pas push votre clef privée liée à votre email sur github