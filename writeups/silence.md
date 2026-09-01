# Silence

| Champ | Valeur |
|---|---|
| Auteur | Ladji |
| Difficulte | Moyen / Duvet |
| Cible | 10.10.0.17 |
| Date | 01/09/2026 |

## Resume
Le site presente Adam Ondra et cache un indice "Silence is golden". Un brute-force ffuf revele un dossier /hidden/ contenant stats.zip, avec un xlsx chiffre en GPG et sa cle privee au meme endroit. Dechiffrement puis inspection du xlsx (fichier zip interne) : 3 identifiants SSH en clair trouves, le troisieme (janja) fonctionne et donne le flag.

## 1. Reconnaissance
nmap -sV 10.10.0.17
- 22/tcp ssh
- 80/tcp http

## 2. Enumeration
- curl page d'accueil : commentaire HTML "Silence is golden"
- robots.txt : 404
- curl -sI : rien d'anormal
- ffuf sur repertoires (wordlist commune) : decouverte de /hidden/
- curl /hidden/ : listing affichant stats.zip

## 3. Exploitation
unzip stats.zip donne ClimbersStats.xlsx.gpg et .hidden-key
gpg --import .hidden-key
gpg --decrypt ClimbersStats.xlsx.gpg > ClimbersStats.xlsx

Un xlsx est en realite une archive zip. Inspection via Python (module zipfile) de xl/sharedStrings.xml : 3 couples identifiants trouves :
- adam / bibliographieSeemsTough2022
- magnus / youtubeIsClimbingToo
- janja / theClimbingMonster

Tentatives SSH :
- adam : Permission denied
- magnus : Permission denied
- janja : connexion reussie, hote "climbing"

cat user.txt donne le flag EPI{4d4M_0ndr4_Ch4n93_9b+}

## 4. Elevation de privileges
Non necessaire, le defi ne demandait qu'un seul flag (valide "resolu" des la soumission du flag utilisateur).

## 5. Analyse de vulnerabilite

### Vulnerabilite 1
- Vulnerabilite : Stockage de mots de passe en clair dans un document
- Composant affecte : ClimbersStats.xlsx
- Type/reference : CWE-312 (Cleartext Storage of Sensitive Information)
- Impact : compromission directe des comptes SSH si le fichier est recupere
- Pourquoi c'est dangereux : un attaquant qui obtient le fichier a directement les mots de passe, sans avoir besoin de les casser
- Preuve d'exploitation : identifiants extraits de xl/sharedStrings.xml, reutilises pour se connecter en SSH (janja)
- Remediation proposee : ne jamais stocker de mots de passe en clair dans un document, utiliser un gestionnaire de secrets

### Vulnerabilite 2
- Vulnerabilite : Cle privee de dechiffrement stockee avec le fichier chiffre
- Composant affecte : stats.zip (.hidden-key a cote de ClimbersStats.xlsx.gpg)
- Type/reference : CWE-522 (Insufficiently Protected Credentials)
- Impact : annule l'interet du chiffrement GPG
- Pourquoi c'est dangereux : quiconque accede a l'archive a tout ce qu'il faut pour dechiffrer le contenu, le chiffrement ne protege plus rien
- Preuve d'exploitation : gpg --import .hidden-key puis gpg --decrypt ont fonctionne directement depuis les fichiers du dossier /hidden/
- Remediation proposee : stocker la cle privee separement (autre serveur, coffre-fort de secrets), jamais dans le meme dossier/archive que les donnees chiffrees

## 6. Preuves
- nmap : 22, 80 ouverts
- ffuf : /hidden/ trouve
- gpg --decrypt : "Good signature"
- xl/sharedStrings.xml : 3 couples login/mdp
- SSH janja : connexion reussie
- cat user.txt : EPI{4d4M_0ndr4_Ch4n93_9b+}

## 7. Ce qu'on en retient
Le chiffrement ne sert a rien si la cle est accessible au meme endroit que les donnees. Un fichier bureautique (xlsx, docx...) est une archive zip : on peut l'inspecter directement sans l'ouvrir dans un tableur, ce qui permet de retrouver des donnees qu'on croyait cachees.
