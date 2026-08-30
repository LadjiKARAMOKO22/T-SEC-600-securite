# S'amuser avec des objets fonctionnels — expliqué simplement

**Informations clés** : port 5001 (le site web piégé) — Flag trouvé : `EPI{h4sK377_C4n_83_r3vsh3ll_4s_W3lL}`

Un site web exécutait vraiment le code qu'on lui envoyait, au lieu de
juste le lire. On a caché un ordre dans notre code pour qu'il lise le
fichier secret pendant son exécution.

Définition RCE (Remote Code Execution) : faire exécuter son propre code
par un serveur à distance, comme si on avait les mains sur son clavier
sans en avoir le droit.
