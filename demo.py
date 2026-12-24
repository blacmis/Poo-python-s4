"""Séance 4 - Démonstration de la hiérarchie d'équipements."""

from datetime import date

from equipement import Equipement, Ordinateur, Serveur, Imprimante


class ContratSupport:
    """N'est pas un équipement, mais sait donner un coût de maintenance."""

    def cout_maintenance(self):
        return 500


def cout_total(elements):
    total = 0
    for element in elements:
        total += element.cout_maintenance()
    return total


def creer_parc():
    return [
        Ordinateur("E01", date(2023, 3, 15), True),
        Serveur("E02", date(2021, 9, 1), 4, "en service"),
        Imprimante("E03", date(2025, 6, 20), True),
        Ordinateur("E04", date(2024, 11, 5), False, "en service"),
        Imprimante("E05", date(2022, 2, 10), False),
    ]


def main():
    parc = creer_parc()

    print("--- Descriptions (polymorphisme) ---")
    for equipement in parc:
        print(equipement.description())

    print("--- Maintenance annuelle, du plus ancien au plus récent ---")
    for equipement in sorted(parc):
        print(f"{equipement.identifiant} {equipement.type_eq} "
              f"{equipement.cout_maintenance()} €")
    print(f"Total : {cout_total(parc)} €")

    print("--- Filtrer par type avec isinstance ---")
    serveurs = [e for e in parc if isinstance(e, Serveur)]
    for serveur in serveurs:
        print(f"Serveur : {serveur.identifiant} {serveur.nb_baies} baies")

    print("--- Duck typing ---")
    print(f"Parc + contrat : {cout_total(parc + [ContratSupport()])} €")

    print("--- Cas refusés ---")
    try:
        Equipement("E99", date(2024, 1, 1))
    except TypeError as erreur:
        print("Refusé :", erreur)
    try:
        Imprimante("E06", date(2024, 1, 1), True, "cassé")
    except ValueError as erreur:
        print("Refusé :", erreur)

    print(repr(serveurs[0]))


if __name__ == "__main__":
    main()