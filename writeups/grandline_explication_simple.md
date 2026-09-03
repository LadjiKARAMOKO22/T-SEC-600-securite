# Grandline - explication simple

Cible : 10.10.0.32 (site web sur le theme One Piece, port 8081)

Le site avait une page "mot de passe oublie" bizarre : au lieu de renvoyer un lien pour reinitialiser le mot de passe, elle le montrait directement, protegee par une "cle secrete". En regardant le site, on a decouvert que le dossier technique du projet (celui qui garde l'historique de toutes les versions du code, normalement prive) etait accessible publiquement par erreur.

On a telecharge tout ce dossier avec un outil (git-dumper), ce qui nous a donne acces a l'historique complet du code, y compris une version plus ancienne ou la cle secrete de l'API etait encore visible avant d'avoir ete "retiree" (mais retirer une info d'une nouvelle version ne l'efface pas de l'ancienne).

Avec cette cle secrete retrouvee, on a essaye plusieurs noms d'utilisateurs bases sur le theme du site (des personnages de One Piece) pour voir lesquels existaient vraiment. Deux comptes ont repondu avec leur mot de passe affiche en clair. On a utilise l'un de ces mots de passe pour se connecter directement sur la machine.

Port : 22 (SSH) et 8081 (site web)
Flag : EPI{1f_1_91V3_uP_noW_1m_9o1N9_7O_r39R37_17}

Ce qu'il faut retenir : un dossier de code source laisse accessible sur un site web peut reveler des secrets qu'on croyait supprimes, et une fonctionnalite qui montre un mot de passe au lieu de le reinitialiser est toujours une mauvaise idee.
