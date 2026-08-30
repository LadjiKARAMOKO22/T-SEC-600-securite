# Le secret de Batman — expliqué simplement

## C'était quoi le défi ?

Une machine sur le réseau hébergeait un petit programme appelé "Gotham Hotline"
(comme une ligne téléphonique d'urgence). Le but : trouver un fichier caché
("le secret") sur cette machine.

## Comment on est rentré

1. **On a regardé les portes ouvertes de la machine** (un scan réseau, comme
   vérifier quelles fenêtres et portes d'une maison ne sont pas fermées à clé).
   On a trouvé 3 "portes" : un espace de fichiers public, un accès à distance,
   et un programme personnalisé qui demandait un mot de passe.

2. **On a trouvé un fichier oublié dans l'espace public**, accessible sans
   compte ni mot de passe — un peu comme trouver un dossier "confidentiel"
   posé sur une table dans un couloir ouvert à tous. Ce fichier contenait
   le code du programme personnalisé.

3. **En lisant ce code, on a trouvé deux erreurs du développeur** :
   - Le mot de passe était écrit en clair dans le code (comme écrire son
     code de carte bancaire au dos de la carte).
   - Le programme prenait ce qu'on lui écrivait et l'exécutait tel quel comme
     une commande, sans vérifier ce qu'il y avait dedans. Un peu comme un
     employé qui recopie mot pour mot n'importe quel message qu'on lui donne,
     même si ce message contient en fait un ordre caché.

4. **On s'est servi de cette 2ᵉ erreur** pour glisser notre propre commande
   dans le message qu'on envoyait, et faire copier le fichier secret
   ("le secret de Batman") dans l'espace public qu'on avait trouvé au début.
   Il ne restait plus qu'à aller le récupérer.

## Le résultat

On a récupéré le contenu du fichier secret : un code de validation
(le "drapeau") qui prouve que le défi est réussi.

## Pourquoi c'est un vrai problème de sécurité (pas juste un jeu)

- Un mot de passe écrit en clair dans un code, c'est comme une clé sous le
  paillasson : si quelqu'un de mal intentionné trouve le code (même par
  accident), il a accès à tout.
- Un programme qui exécute n'importe quel texte qu'on lui donne comme une
  commande, c'est une porte grande ouverte : dans la vraie vie, un attaquant
  pourrait aller bien plus loin que lire un simple fichier (voler des
  données, prendre le contrôle de la machine, etc.).

## Comment on corrigerait ça dans un vrai système

- Ne jamais écrire un mot de passe "en dur" dans le code : le garder à part,
  dans un endroit protégé.
- Ne jamais faire confiance à ce qu'un utilisateur écrit avant de l'utiliser
  dans une commande : toujours vérifier/filtrer ce qui est autorisé.
