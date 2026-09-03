# Silence n 2 - explication simple

Cible : 10.10.0.64 (meme machine que le defi Silence original)

Ce defi demande le flag root, donc il fallait aller plus loin que la premiere fois. On a d'abord refait la meme technique que Silence (dechiffrer un fichier Excel pour trouver des mots de passe) pour retrouver un premier acces.

En regardant plus loin sur la machine, on a trouve un service de partage de fichiers (Samba) actif uniquement en interne, mal configure : on pouvait s'y connecter sans mot de passe et y ecrire des fichiers, comme si on etait un autre utilisateur (adam). On en a profite pour y deposer notre propre cle de connexion, ce qui nous a permis de se connecter directement en tant qu'adam, sans mot de passe.

Une fois connecte en adam, on a remarque qu'un petit script lui appartenant etait execute automatiquement toutes les minutes par le systeme, avec les droits root (l'utilisateur le plus puissant de la machine) - et ce script pouvait etre modifie par n'importe qui. On y a ajoute deux lignes de commande. A l'execution suivante (une minute plus tard), ces commandes ont ete lancees avec les droits root, ce qui nous a permis d'obtenir un acces complet a la machine.

Port : 80 (site web) et 22 (SSH)
Flag : EPI{4D4m_0nDr4_51L3nC3_7H3_h4RD357_r0u73_3V3r_9c}

Ce qu'il faut retenir : un partage de fichiers ouvert a tout le monde, ou un script automatique modifiable par n'importe qui, peuvent suffire a prendre le controle total d'une machine, meme sans faille technique compliquee.
