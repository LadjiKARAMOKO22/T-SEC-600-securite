# Bloc "Analyse de vulnérabilité" — à copier dans chaque write-up

À coller dans la section `## Analyse de vulnérabilité` de chaque `writeups/<challenge>.md` (couvre `vuln1-3`, `report4`).

```markdown
### Vulnérabilité : <nom précis, ex. "Injection SQL en aveugle basée sur booléen">

- **Composant affecté** : <ex. paramètre `id` de `/product.php`, CMS X version Y>
- **Type / référence** : <ex. CWE-89, OWASP A03:2021 - Injection>
- **Impact** : <ex. lecture arbitraire de la base de données, contournement d'authentification>
- **Pourquoi c'est dangereux** : <expliquer le risque réel en langage précis : ce qu'un attaquant
  pourrait faire concrètement dans un contexte de production — pas juste "ça marche">
- **Preuve d'exploitation** : <lien vers la capture/commande dans la section Exploitation>
- **Remédiation proposée** : <ex. requêtes préparées / paramétrées, validation stricte des entrées,
  principe du moindre privilège sur le compte SQL, mise à jour de version, durcissement de la
  configuration (ex. désactiver l'exécution de scripts dans le dossier uploads)>
```

## Rappel des critères associés

- `vuln1` — le nom exact de la faille + le composant affecté + l'impact doivent être identifiables sans ambiguïté.
- `vuln2` — le risque doit être expliqué (pas juste constaté) : qu'est-ce qu'un attaquant réel ferait avec ça ?
- `report4` — vocabulaire de cybersécurité précis (CWE/OWASP quand pertinent), pas d'approximation ("un truc de sécu cassé").
- Remédiation — toujours réaliste et applicable (pas "réécrire toute l'application"), au moins une par vulnérabilité majeure exploitée.
