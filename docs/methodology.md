# Méthodologie de pentest — Boot2Root

Cette méthodologie couvre `recog1-3`, `challs1-3` et sert de trame pour chaque write-up (`write-up5`).
Appliquez-la à **chaque** machine, même les faciles : c'est ce qui prouve une vraie démarche (`recog2`) plutôt qu'un exploit copié-collé.

## 0. Avant de commencer

- [ ] Créer `writeups/<nom_challenge>.md` à partir de `writeups/TEMPLATE.md`
- [ ] Créer `recon/<nom_challenge>/` pour stocker les scans bruts
- [ ] Noter l'IP/le nom de la cible et l'heure de début (utile pour se souvenir de l'ordre des actions en soutenance)

## 1. Reconnaissance (recog1)

Objectif : comprendre la surface d'attaque avant de toucher à quoi que ce soit.

- Scan de ports complet (pas juste le top 1000) pour ne rien manquer :
  `nmap -p- -T4 -oA recon/<cible>/full_tcp <IP>`
- Scan de version/scripts par défaut sur les ports ouverts trouvés :
  `nmap -sC -sV -p<ports> -oA recon/<cible>/detail <IP>`
- Si scan UDP pertinent : `nmap -sU --top-ports 100 <IP>`
- Identifier : OS probable, services, versions exactes, technologies (CMS, framework), points d'entrée (formulaires, API, ports non standards).
- **Documenter tout de suite** dans le write-up, même si rien n'est exploité encore — c'est la preuve de méthodologie (`recog1`, `recog3`).

## 2. Énumération

Approfondir chaque service ouvert.

- Web : arborescence (`gobuster`/`ffuf`), technologies (`whatweb`), sous-domaines/vhosts si pertinent, code source, commentaires, fichiers robots.txt/sitemap.
- SMB/FTP/NFS : partages accessibles en anonyme, fichiers laissés là par erreur.
- Autres services : bannières, versions, configuration par défaut.
- Rechercher les CVE connues pour les versions identifiées (`searchsploit`, base CVE).

C'est cette étape qui débloque le premier flag "user" (`challs1`).

## 3. Exploitation

- Formuler une hypothèse ("je pense que X est vulnérable à Y parce que Z") **avant** de lancer un outil au hasard — c'est ce qu'on vous demandera de justifier en soutenance (`compliance1`).
- Documenter la commande exacte utilisée et son output réel, pas un résumé (`write-up3`).
- Si un outil automatique (Metasploit, script public) est utilisé : être capable d'expliquer ce qu'il fait précisément en interne. Un exploit qu'on ne sait pas expliquer = 0 en soutenance même si le flag est obtenu.

## 4. Élévation de privilèges

- Énumération systématique après l'accès initial : `linpeas.sh` / `winpeas.exe` en premier réflexe, puis vérification manuelle des pistes qu'ils remontent (SUID, cron, sudo -l, services, kernel).
- Ne pas se contenter du premier script trouvé : comprendre **pourquoi** ça marche (mauvaise config sudoers ? kernel exploit ? cron en root qui exécute un fichier modifiable ?).
- C'est cette étape qui débloque le flag "root" (`challenge2`) et boucle la "chaîne d'exploitation complète" démontrable en live (`exploit1`).

## 5. Reporting (immédiatement après, pas en fin de projet)

- Compléter le write-up pendant que c'est frais, pas 3 semaines après.
- Remplir le bloc vulnérabilité (`docs/remediation_template.md`) : nom précis, composant affecté, impact, risque, remédiation (`vuln1-3`).
- Ajouter les preuves : capture du flag, capture de l'exploitation, éventuellement un script (`write-up4`).
- Relire pour la cohérence de structure avec les autres write-ups (`write-up5`, `report1`).

## 6. Revue croisée avec le binôme (obligatoire)

À la fin de chaque challenge, la personne qui ne l'a pas résolu doit :
- [ ] Lire le write-up en entier
- [ ] Reproduire mentalement (ou réellement) chaque commande
- [ ] Pouvoir répondre à "pourquoi cette vulnérabilité existe" et "que ferait-on pour la corriger" sans relire ses notes

C'est exactement ce que l'évaluateur testera (`exploit2`) : il peut demander à n'importe qui d'expliquer n'importe quel challenge du groupe.

## 7. Préparation de la soutenance

- [ ] Choisir 1 chaîne d'exploitation complète (du premier accès au flag root) que chaque membre peut démontrer en live sans notes (`exploit1`)
- [ ] Chaque membre relit **tous** les write-ups du groupe, pas seulement les siens
- [ ] Préparer une explication vulgarisée (sans jargon) d'un challenge, pour un public non technique (`pres1`) — s'entraîner à voix haute
- [ ] Réviser les concepts théoriques cités dans le sujet : tunneling SSH, port forwarding, hashing, élévation de privilèges (`pres2`)
- [ ] Vérifier que même les challenges scorés sur la plateforme mais non rédigés en write-up peuvent être réexpliqués (`exploit3`)
- [ ] Préparer 2-3 phrases sur : différence pentest pédagogique encadré vs attaque réelle (autorisation, périmètre, éthique, droit) (`compliance2`)
- [ ] Préparer un retour critique honnête : ce qui a marché, ce qui a été appris, ce qui serait fait différemment (`compliance3`)
- [ ] Vérifier l'historique Git : commits fréquents et atomiques, pas un seul commit `add files` à la fin (`pres3`)
