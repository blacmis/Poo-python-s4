## Séance 4 - Observations

### 1. Classe fille sans `cout_maintenance`

J'ai créé une classe `Scanner(Equipement)` qui ne définit pas `cout_maintenance`. Dès que j'essaie de créer un objet, Python lève une `TypeError` : « Can't instantiate abstract class Scanner without an implementation for abstract method 'cout_maintenance' ». L'erreur arrive donc tout de suite, à l'instanciation, et le message nomme la méthode manquante. La classe abstraite joue bien son rôle de contrat : une fille incomplète ne peut pas exister.

### 2. Constructeur sans `super().__init__(...)`

J'ai écrit une classe fille dont le constructeur n'appelle pas `super().__init__`. La création de l'objet réussit sans aucune erreur. Le problème n'apparaît que plus tard, quand on utilise l'objet : `description()` lève une `AttributeError: 'Bug' object has no attribute '_identifiant'`. Le message parle de `_identifiant` (l'attribut interne derrière la propriété), ce qui n'aide pas à deviner qu'il manque un appel à `super()`. Avec cet oubli, la validation de l'identifiant et de l'état est aussi contournée.

### 3. Ajouter un type `Scanner`

Il suffit d'écrire une nouvelle classe `Scanner(Equipement)` avec son `type_eq`, son constructeur (avec `super().__init__`), `cout_maintenance` et, si besoin, `description`. Cela représente une dizaine de lignes, et aucune ligne existante n'est modifiée : ni `Equipement`, ni les autres classes filles, ni les boucles de `demo.py`, qui fonctionnent par polymorphisme. C'est le gain principal par rapport à une seule classe avec un `if` sur le type, qu'il aurait fallu modifier partout.