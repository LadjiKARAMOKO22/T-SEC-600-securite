# EXEGOL — I AM ROOT — Repository

Projet Epitech T-SEC-600 · Binôme : `<Nom1>` & `<Nom2>` · Groupe : `<Groupe>`

> ⚠️ Ce dépôt doit rester **privé** (jamais public, jamais partagé entre groupes, jamais de write-up/flag posté en ligne — c'est une règle du sujet, sous peine de malus).

## Objectif

Résoudre une série de challenges Boot2Root sur la plateforme d'entraînement, documenter chaque challenge résolu, et être capable de tout réexpliquer/redémontrer en soutenance — y compris le travail du coéquipier.

## Structure du dépôt

```
exegol-pentest/
├── README.md                  ce fichier
├── CHECKLIST.md                suivi des 30 succès Moodle (Réalisations du cours)
├── docs/
│   ├── methodology.md          méthodologie de pentest (recon → enum → exploit → privesc → report)
│   ├── tools_cheatsheet.md      outils par catégorie (réseau, web, crypto/hash, exploitation/privesc)
│   └── remediation_template.md bloc "analyse de vulnérabilité" réutilisable dans chaque write-up
├── writeups/
│   ├── TEMPLATE.md             squelette à copier pour chaque challenge
│   └── nom_du_challenge.md     un fichier par challenge résolu (snake_case, cf règle du sujet)
├── recon/                      scans bruts (nmap, gobuster, etc.), un sous-dossier par cible
└── loot/                       hashes, creds trouvés, fichiers exfiltrés (jamais commit un vrai mot de passe en clair sans contexte)
```

## Règle de nommage des write-ups

Chaque challenge résolu = **un fichier** `writeups/nom_du_challenge_en_snake_case.md`, copié depuis `writeups/TEMPLATE.md`. Ne jamais tout mettre dans un seul fichier fourre-tout.

## Workflow Git (pres3)

- `git init` dès le premier jour, avant même le premier scan.
- Un commit dès qu'une étape est franchie (pas un seul commit à la fin) : ajout d'un scan, avancée dans l'exploitation, rédaction d'une section de write-up, obtention d'un flag.
- Messages de commit descriptifs et atomiques, à l'impératif, ex :
  - `recon: nmap full port scan sur <cible>`
  - `exploit: RCE via upload de fichier PHP sur <challenge>`
  - `writeup: rédaction section privesc pour <challenge>`
  - `docs: ajout du template de remédiation`
- Éviter les commits `wip`, `update`, `fix` sans contexte.

## Répartition en binôme

Même si vous vous répartissez les challenges, **chacun doit être capable d'expliquer et de redémontrer TOUS les challenges du groupe**, y compris ceux résolus par l'autre — l'évaluateur peut choisir n'importe quel challenge pour n'importe qui (voir `docs/methodology.md` § revue croisée).

## Soutenance

Voir `docs/methodology.md` § préparation de la soutenance pour la check-list de présentation (exploit1-3, pres1-3, compliance1-3).
