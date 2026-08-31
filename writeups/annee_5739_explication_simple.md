# Année 5739 — expliqué simplement

**Informations clés** : port 5739 (le site web piégé) — Flag trouvé : `EPI{1_w1LL_s0lv3_p37R1F1C4710N}`

Un site proposait une calculatrice : on écrit "24*60*60", elle donne le
résultat. Sauf qu'au lieu de vérifier que c'est bien un calcul, elle
exécutait tout ce qu'on lui envoyait comme du vrai code informatique —
un peu comme un interprète qui traduirait fidèlement n'importe quel ordre
qu'on lui glisse, même dangereux, tant que c'est écrit dans la bonne
langue.

On a donc remplacé le calcul par un ordre caché : "va lire le fichier
secret". La calculatrice l'a exécuté sans se méfier, et nous a renvoyé
le contenu du fichier secret directement dans le résultat.

Définition "injection de code" : glisser ses propres instructions dans
un système qui fait confiance à ce qu'on lui envoie, pour lui faire faire
autre chose que prévu.
