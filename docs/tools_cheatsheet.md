# Cheat-sheet outils par catégorie

Pour valider `tools1-4`, il faut pouvoir **citer plusieurs outils pertinents par famille et en démontrer un en pratique**. Cochez ceux que vous avez réellement utilisés et documentés dans un write-up.

## tools1 — Réseau (scan / énumération de services)

| Outil | Usage | Exemple |
|---|---|---|
| `nmap` | scan de ports, détection de version/OS, scripts NSE | `nmap -p- -sC -sV -oA out <IP>` |
| `masscan` | scan de ports très rapide sur de larges plages | `masscan -p1-65535 <IP> --rate 1000` |
| `netcat` / `ncat` | tester un port, bannière, tunnel simple | `nc -nv <IP> <port>` |
| `rustscan` | scan rapide + passe la main à nmap | `rustscan -a <IP> -- -sC -sV` |

## tools2 — Web (proxy d'interception, brute force de répertoire)

| Outil | Usage | Exemple |
|---|---|---|
| Burp Suite / OWASP ZAP | proxy d'interception, modification de requêtes à la volée | intercepter une requête POST et modifier un paramètre |
| `gobuster` | brute force de répertoires/fichiers/sous-domaines | `gobuster dir -u http://<IP> -w wordlist.txt -x php,txt` |
| `ffuf` | fuzzing rapide (répertoires, paramètres, vhosts) | `ffuf -u http://<IP>/FUZZ -w wordlist.txt` |
| `whatweb` / `wappalyzer` | fingerprint technologies web | `whatweb http://<IP>` |
| `sqlmap` | détection/exploitation d'injections SQL | `sqlmap -u "http://<IP>/page?id=1" --dbs` |

## tools3 — Cryptographie / hachage (identification, craquage)

| Outil | Usage | Exemple |
|---|---|---|
| `hashcat` | craquage de hash (GPU) | `hashcat -m 0 hash.txt rockyou.txt` |
| `john` (John the Ripper) | craquage de hash / fichiers protégés (zip, ssh key) | `john --wordlist=rockyou.txt hash.txt` |
| `hash-identifier` / `hashid` | identifier un type de hash | `hashid '<hash>'` |
| `CyberChef` | décodage (base64, ROT13, XOR...), analyse de format | via interface web locale |

## tools4 — Exploitation / élévation de privilèges

| Outil | Usage | Exemple |
|---|---|---|
| `linpeas.sh` / `winpeas.exe` | énumération automatique des pistes de privesc | `./linpeas.sh -a > linpeas_out.txt` |
| `Metasploit` (`msfconsole`) | framework d'exploitation, modules prêts à l'emploi | `use exploit/...` puis `set RHOSTS <IP>` |
| GTFOBins / LOLBAS | savoir détourner un binaire SUID/sudo légitime | consultation en ligne, méthode manuelle |
| `searchsploit` | rechercher un exploit public pour une version identifiée | `searchsploit apache 2.4.49` |
| script d'exploit custom (Python) | quand rien de prêt à l'emploi ne convient | `pwntools`, `requests`, socket brut |

> Astuce : pour chaque outil utilisé, notez dans le write-up **pourquoi celui-là plutôt qu'un autre** — c'est ce qui prouve la justification des choix (`compliance1`).
