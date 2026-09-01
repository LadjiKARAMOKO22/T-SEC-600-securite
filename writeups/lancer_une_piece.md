# Lancer une pièce

| Champ | Valeur |
|---|---|
| Auteur principal | Ladji |
| Relu/reproduit par | <à compléter par ton coéquipier> |
| Difficulté / groupe | Facile / Duvet |
| Cible | 10.10.0.28 |
| Date | 01/09/2026 |

## Résumé
Le site web (thème "The Witcher") cachait un chemin d'accès sous forme de dossiers imbriqués, chaque dossier étant une seule lettre, épelant une phrase de la chanson "Toss a Coin to Your Witcher". Une fois le chemin complet reconstitué par brute-force récursif, la page finale contenait des identifiants SSH cachés dans le HTML (texte en `display:none`). La connexion SSH a permis de lire directement le flag.

## 1. Reconnaissance
```bash
$ nmap -Pn -sV -sC -p- 10.10.0.28
```
Ports trouvés : 22/tcp (OpenSSH), 80/tcp (Apache).

## 2. Énumération
```bash
$ curl -s http://10.10.0.28/
```
Page d'accueil avec l'indice : *"Don't fight it, you know you want to sing it, it might even help you out."*

Brute-force de répertoires avec ffuf :
```bash
$ ffuf -u http://10.10.0.28/FUZZ -w /usr/share/dirb/wordlists/common.txt -mc 200,301,302,403 -t 50
```
Découverte d'un dossier `t` (301). En explorant `/t/`, indice supplémentaire : *"Do you know the lyrics? this one is pretty famous!"*

Chaque sous-dossier ne contenait qu'une seule lettre suivante. Utilisation de la récursion ffuf avec une wordlist d'une seule lettre (a-z, 0-9, `_`, `-`, `%20`) pour reconstituer automatiquement tout le chemin :
```bash
$ ffuf -u http://10.10.0.28/t/FUZZ -w single_chars.txt -mc 200,301,302,403 -recursion -recursion-depth 60 -t 20
```
Chemin final reconstitué : `/t/o/s/s/_/a/_/c/o/i/n/_/t/o/_/y/o/u/r/_/w/i/t/c/h/e/r/_/o/h/_/v/a/l/l/e/y/_/o/f/_/p/l/e/n/t/y/` (= "toss_a_coin_to_your_witcher_oh_valley_of_plenty").

## 3. Exploitation
```bash
$ curl -s "http://10.10.0.28/t/o/s/s/.../plenty/"
```
La page contenait un paragraphe caché (`style="display: none;"`) avec des identifiants :
```html
<p style="display: none;">jaskier:YouHaveTheMostIncredibleNeckItsLikeASexyGoose</p>
```

```bash
$ sshpass -p 'YouHaveTheMostIncredibleNeckItsLikeASexyGoose' ssh jaskier@10.10.0.28
$ cat user.txt
EPI{R3Sp3C7_D03sNT_M4k3_h1S70rY}
```

**Flag user** : `EPI{R3Sp3C7_D03sNT_M4k3_h1S70rY}`

## 4. Élévation de privilèges
Non applicable : un seul flag "user" demandé.

## 5. Analyse de vulnérabilité

### Vulnérabilité : Divulgation d'identifiants via contenu HTML caché (Sensitive Data Exposure)
- **Composant affecté** : page web finale du parcours de brute-force, identifiants insérés en `display:none`
- **Type / référence** : CWE-200 (Exposure of Sensitive Information), OWASP A01:2021 - Broken Access Control
- **Impact** : accès SSH complet avec un compte valide
- **Pourquoi c'est dangereux** : masquer visuellement une donnée sensible dans le HTML ne la protège pas — elle reste lisible dans le code source par n'importe qui
- **Preuve d'exploitation** : voir section 3
- **Remédiation proposée** : ne jamais transmettre de secrets au client, même "cachés" visuellement ; les identifiants doivent être générés/distribués par un canal séparé et authentifié

### Vulnérabilité secondaire : Chemins d'accès cachés par obscurité (Security by Obscurity)
- **Composant affecté** : structure d'URL en dossiers imbriqués
- **Type / référence** : CWE-656 (Reliance on Security Through Obscurity)
- **Pourquoi c'est dangereux** : cacher un chemin ne remplace pas un vrai contrôle d'accès — un brute-force automatisé le retrouve en quelques secondes
- **Remédiation proposée** : protéger les ressources sensibles par une authentification réelle, pas par un nom de chemin difficile à deviner

## 6. Preuves
- Sortie ffuf avec récursion (section 2)

## 7. Ce qu'on en retient
Cacher une information (chemin, identifiants) sans contrôle d'accès réel n'est pas une protection — un outil de brute-force automatisé la retrouve facilement.
