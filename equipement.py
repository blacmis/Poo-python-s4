
from abc import ABC, abstractmethod


class Equipement(ABC):

    # Attributs de classe
    type_eq = "Équipement"
    garantie_jours = 730
    ETATS_AUTORISES = ("neuf", "en service", "en panne")

    # Constructeur
    def __init__(self, identifiant, date_achat, etat="neuf"):
        if not self.identifiant_valide(identifiant):
            raise ValueError(
                f"Identifiant invalide : {identifiant!r}"
            )

        self._identifiant = identifiant
        self.date_achat = date_achat
        self.etat = etat

    # Méthode abstraite : coût annuel de maintenance
    @abstractmethod
    def cout_maintenance(self):
        pass

    # Méthode concrète : description
    def description(self):
        return f"[{self.identifiant}] {self.type_eq} - {self.etat}"

    # Méthode statique : validation de l'identifiant
    @staticmethod
    def identifiant_valide(identifiant):
        return (
            isinstance(identifiant, str)
            and len(identifiant) == 3
            and identifiant[0] == "E"
            and identifiant[1:].isdigit()
        )

    # Propriété identifiant : lecture seule
    @property
    def identifiant(self):
        return self._identifiant

    # Getter de l'état
    @property
    def etat(self):
        return self._etat

    # Setter de l'état avec validation
    @etat.setter
    def etat(self, valeur):
        if valeur not in self.ETATS_AUTORISES:
            raise ValueError(
                f"État invalide : {valeur!r} "
                f"(états autorisés : "
                f"{', '.join(self.ETATS_AUTORISES)})"
            )

        self._etat = valeur

    # Représentation pour l'utilisateur
    def __str__(self):
        return f"{self.identifiant} | {self.type_eq} | {self.etat}"

    # Représentation pour le développeur
    def __repr__(self):
        return (
            f"{type(self).__name__}({self.identifiant!r}, "
            f"{self.date_achat!r}, "
            f"{self.etat!r})"
        )

    # Comparaison de deux équipements
    def __eq__(self, autre):
        if not isinstance(autre, Equipement):
            return NotImplemented

        return self.identifiant == autre.identifiant

    # Hachage
    def __hash__(self):
        return hash(self.identifiant)

    # Comparaison pour le tri
    def __lt__(self, autre):
        if not isinstance(autre, Equipement):
            return NotImplemented

        return (
            self.date_achat, self.identifiant
        ) < (
            autre.date_achat, autre.identifiant
        )

    # Mise à jour de l'état
    def changer_etat(self, nouvel_etat):
        self.etat = nouvel_etat

    # Vérification de l'état
    def est_en_panne(self):
        return self.etat == "en panne"

    # Déterminer l'ancienneté en jours
    def anciennete(self, aujourd_hui):
        return (aujourd_hui - self.date_achat).days

    # Vérifier si la garantie a expiré
    def garantie_expiree(self, aujourd_hui):
        return self.anciennete(aujourd_hui) > self.garantie_jours

    # Vérifier si l'équipement doit être renouvelé
    def a_renouveler(self, aujourd_hui):
        return (
            self.est_en_panne()
            or self.garantie_expiree(aujourd_hui)
        )
class Ordinateur(Equipement):

    type_eq = "Ordinateur"

    def __init__(self, identifiant, date_achat, portable, etat="neuf"):
        super().__init__(identifiant, date_achat, etat)
        self.portable = portable

    def cout_maintenance(self):
        return 80 if self.portable else 55

    def description(self):
        type_ordinateur = "portable" if self.portable else "fixe"
        return f"{super().description()} ({type_ordinateur})"
    
class Serveur(Equipement):

    type_eq = "Serveur"

    def __init__(self, identifiant, date_achat, nb_baies, etat="neuf"):
        super().__init__(identifiant, date_achat, etat)
        self.nb_baies = nb_baies

    def cout_maintenance(self):
        return 250 + (40 * self.nb_baies)

    def description(self):
        return f"{super().description()} ({self.nb_baies} baies)"

class Imprimante(Equipement):

    type_eq = "Imprimante"

    def __init__(self, identifiant, date_achat, reseau, etat="neuf"):
        super().__init__(identifiant, date_achat, etat)
        self.reseau = reseau

    def cout_maintenance(self):
        return 45 if self.reseau else 25

    def description(self):
        connexion = "connexion réseau" if self.reseau else "connexion locale"
        