import csv

def extract_domain(email):
    """Extrait le domaine d'un email (tout après le @)."""
    if "@" not in email:
        return None
    return email.split("@")[-1].lower().strip()


def load_data(path):
    """Charge un CSV simple sans header, retourne une liste de tuples (name, contact)."""
    rows = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 2:
                continue
            name = row[0].strip()
            contact = row[1].strip()
            rows.append((name, contact))
    return rows


def is_email(contact):
    """Vérifie si le moyen de contact est un email."""
    return "@" in contact and "." in contact


def filter_last_year(rows):
    """Garde uniquement les entreprises avec un email valide."""
    filtered = []
    for name, contact in rows:
        if is_email(contact):
            filtered.append((name, contact))
    return filtered


def build_lookup(rows):
    """Construit deux sets : noms normalisés + domaines."""
    names = set()
    domains = set()

    for name, contact in rows:
        names.add(name.lower().strip())
        if is_email(contact):
            domains.add(extract_domain(contact))

    return names, domains


def diff_csv(last_year_path, this_year_path, output_path="Clean-list.csv"):
    # charge les données
    last_year = load_data(last_year_path)
    this_year = load_data(this_year_path)

    # garde seulement last year avec vrai email
    last_year = filter_last_year(last_year)

    # sets pour comparaison
    this_year_names, this_year_domains = build_lookup(this_year)

    results = []

    for name, email in last_year:
        lname = name.lower().strip()
        domain = extract_domain(email)

        # Vérifie si match par nom
        if lname in this_year_names:
            continue

        # Vérifie si match par domaine email
        if domain in this_year_domains:
            continue

        # sinon → entreprise NON contactée cette année
        results.append((name, email))

    # écrit le résultat
    with open(output_path, "w", newline='', encoding="utf-8") as f:
        writer = csv.writer(f)
        for row in results:
            writer.writerow(row)

    print(f"Fichier généré : {output_path}")


# Exemple d'appel :
diff_csv("Mails_24-25.csv", "25-26.csv")