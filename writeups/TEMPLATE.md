# <Nom du challenge>

| Champ | Valeur |
|---|---|
| Auteur principal | `<Prénom>` |
| Relu/reproduit par | `<Prénom du coéquipier>` |
| Difficulté / groupe | `<ex. Facile / Web>` |
| Cible | `<IP ou nom de la machine>` |
| Date | `<jj/mm/aaaa>` |

## Résumé

<2-3 phrases : quelle vulnérabilité, quel chemin d'attaque, résultat final (user + root ?).>

## 1. Reconnaissance

<Commandes tapées + output réel (tronqué si très long, mais représentatif). Ports/services trouvés, technologies identifiées.>

```bash
$ nmap -p- -T4 <IP>
<output>
```

## 2. Énumération

<Ce qui a été découvert en creusant chaque service : arborescence web, versions précises, fichiers exposés, comptes potentiels, etc.>

```bash
$ gobuster dir -u http://<IP> -w wordlist.txt
<output>
```

## 3. Exploitation

<Hypothèse de départ, technique utilisée (injection, brute force, upload, OSINT, tunneling...), outil(s), commande(s) et output réel, jusqu'à l'obtention de l'accès initial / du flag user.>

```bash
$ <commande>
<output>
```

**Flag user** : `EPI{...}`

## 4. Élévation de privilèges

<Énumération post-exploitation (linpeas/manuel), piste trouvée, pourquoi elle fonctionne, commande d'exploitation, obtention du root.>

```bash
$ <commande>
<output>
```

**Flag root** : `EPI{...}`

## 5. Analyse de vulnérabilité

<Coller ici le bloc de `docs/remediation_template.md` rempli — une entrée par vulnérabilité exploitée.>

## 6. Preuves

- Capture d'écran / script : `<lien relatif, ex. ../recon/<challenge>/screenshot.png>`
- Autre artefact : `<pcap, script custom, etc.>`

## 7. Ce qu'on en retient

<1-3 phrases : ce qui a été appris, ce qui a été difficile, ce qui serait fait différemment avec le recul — utile aussi pour la soutenance (`compliance3`).>
