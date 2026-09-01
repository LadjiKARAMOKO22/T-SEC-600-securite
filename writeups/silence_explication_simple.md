# Silence - explication simple

Cible : 10.10.0.17 (port 80 site web, port 22 SSH)

Le site parlait d'un grimpeur (Adam Ondra) et cachait un indice "le silence est d'or". En cherchant les dossiers caches du site, on a trouve un dossier secret contenant un fichier zip. Dedans : un fichier Excel verrouille (chiffre) ET la cle qui permet de le deverrouiller, les deux etaient au meme endroit, ce qui est une erreur classique (autant ne pas verrouiller du tout).

On a utilise la cle pour deverrouiller le fichier Excel. Un fichier Excel est en realite une sorte de dossier zip deguise : en l'ouvrant "a la main" on a trouve 3 mots de passe ecrits en clair a l'interieur, caches dans les donnees internes du fichier.

On a essaye ces 3 mots de passe pour se connecter en SSH (connexion a distance sur un autre ordinateur). Les deux premiers n'ont pas marche, le troisieme (janja / theClimbingMonster) a fonctionne et nous a donne acces a la machine, ou on a trouve le flag.

Port : 80 (site web) et 22 (SSH)
Flag : EPI{4d4M_0ndr4_Ch4n93_9b+}

Ce qu'il faut retenir : ne jamais stocker un mot de passe en clair dans un fichier, et ne jamais mettre la cle de deverrouillage au meme endroit que ce qu'elle deverrouille.
