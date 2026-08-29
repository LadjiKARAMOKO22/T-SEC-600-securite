# Checklist des succès Moodle (Réalisations du cours)

Cochez au fur et à mesure. "Où" indique l'emplacement du repo qui prouve le succès.

## Reconnaissance & méthodologie

- [ ] `recog1` — plusieurs cibles étudiées, structure/services/points d'entrée documentés → `recon/<cible>/` + section 1 de chaque write-up
- [ ] `recog2` — méthodologie complète et explicable (recon → énum → exploit → privesc → rapport) → `docs/methodology.md` suivie sur au moins 2-3 challenges
- [ ] `recog3` — au moins un `.md` documente précisément étapes/techniques/outils → n'importe quel `writeups/*.md` bien rempli

## Challenges résolus

- [ ] `challs1` — au moins un flag "user" par énumération → 1er flag obtenu
- [ ] `challenge2` — au moins un flag "root" (Boot2Root complet) → privesc réussie sur au moins une machine
- [ ] `défis3` — challenges de plusieurs groupes/niveaux, pas seulement les plus faciles → varier web/réseau/crypto et facile/moyen/difficile

## Outils

- [ ] `tools1` — outil réseau démontré (scan/énumération de services) → nmap ou équivalent dans un write-up
- [ ] `tools2` — outil web démontré (proxy d'interception ou brute force de répertoire) → Burp/ZAP ou gobuster/ffuf dans un write-up
- [ ] `tools3` — outil crypto/hash démontré → hashcat/john dans un write-up
- [ ] `tools4` — outil d'exploitation/privesc démontré → linpeas/Metasploit/script custom dans un write-up

## Write-ups

- [ ] `write-up1` — un fichier `.md` par challenge résolu
- [ ] `write-up2` — nommage strict `nom_du_challenge_en_snake_case.md`
- [ ] `write-up3` — techniques + outils + commandes/output réels dans chaque fichier
- [ ] `write-up4` — preuves incluses ou liées (captures, scripts)
- [ ] `write-up5` — même structure/méthodologie d'un write-up à l'autre → tous copiés depuis `writeups/TEMPLATE.md`

## Exploitation & démonstration live

- [ ] `exploit1` — démo live d'une chaîne d'exploitation complète, accès initial → root
- [ ] `exploit2` — capable d'expliquer en détail un challenge choisi par l'évaluateur, même résolu par le coéquipier → revue croisée faite (§6 de `docs/methodology.md`)
- [ ] `exploit3` — capable d'expliquer un challenge scoré sur la plateforme mais non rédigé en write-up

## Vulnérabilités

- [ ] `vuln1` — vulnérabilité identifiée précisément (nom + composant + impact) → bloc `docs/remediation_template.md` rempli dans chaque write-up
- [ ] `vuln2` — risque réel expliqué (pas juste "ça marche")
- [ ] `vuln3` *(si présent dans la grille)* — remédiation réaliste proposée pour au moins une vulnérabilité

## Qualité des rapports

- [ ] `report1` / `rapport1` — rapports clairs, structurés, sans incohérences
- [ ] `report2` / `rapport2` — un write-up choisi au hasard est techniquement exact et reproductible par un tiers → faire relire un write-up par un camarade externe au binôme pour test
- [ ] `report3` / `rapport3` — convention de nommage + structure de dossiers respectées → structure de ce repo suivie telle quelle
- [ ] `report4` / `rapport4` — vocabulaire cybersécurité précis, esprit d'analyse

## Soutenance

- [ ] `pres1` — vulgarisation pour public non technique préparée et répétée
- [ ] `pres2` — révision des concepts théoriques (tunneling SSH, port forwarding, hashing, privesc) pour répondre à 2 questions techniques
- [ ] `pres3` — Git utilisé correctement dès le début : commits fréquents, atomiques, messages descriptifs

## Posture professionnelle

- [ ] `compliance1` — capable de justifier chaque choix et de reproduire ce qui a été rendu
- [ ] `compliance2` — différence pentest pédagogique encadré vs attaque réelle explicable par chaque membre
- [ ] `compliance3` — recul critique préparé (ce qui a marché / ce qui a été appris / ce qui serait fait différemment)
