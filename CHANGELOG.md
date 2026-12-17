# Änderungen

## 0.1.4
- Die Einstellungen zeigen ganz oben die **laufende Version** (auch in `/api/settings` und `/api/health` als `version`), damit man nach einem Update sieht, ob die neue Version wirklich läuft.
- **Fehler behoben: Die Einstellungen „Datenbank-Cache“, „Maximale Verbindungen“ und „Speicher begrenzen“ wurden nur gespeichert und nie an die Node weitergegeben.** Jetzt schreibt der Pool sie in `node-tuning.env`, die die Node beim Start liest (nur Werte, die vom Standard abweichen). Sie wirken nach einem Neustart der App; liest die Node die Datei vor dem Pool, braucht es einen zweiten Neustart. Nicht mit einer echten Node getestet.
- „Speicher begrenzen“ heißt jetzt **„Prune-Modus (Speicher begrenzen)“**, mit klarerem Hilfetext.

## 0.1.3
- Spendenzeile (Projekt-Reiter): Die erste Adresse ist eine Bitcoin-Cash-Adresse und heißt jetzt „BCH“ (vorher „BCH2“). Es gibt keine BCH2-Spendenadresse. Keine weitere Änderung.

## 0.1.2
- Das Logo oben rechts im Dashboard ist jetzt dasselbe Icon wie im App Store und als Tab-Symbol (Münze mit Spitzhacken, eigene Farbe je Coin). Keine Funktionsänderung.

## 0.1.1
- Neues Icon je Coin (Farbverlauf, eigene Farbe); Tab-Symbol des Dashboards ist jetzt dasselbe wie das Icon im App Store. Keine Funktionsänderung.

## 0.1.0
Erste Version des BCH2 Solo Pools. Der Pool-Kern (Segwit-Coinbase mit Witness-Commitment) stammt aus dem DigiByte Solo Pool, die Adressen (CashAddr) und die Oberfläche aus dem Bitcoin Cash Solo Pool.
- Node: **Bitcoin Cash II Core 27.0.4** (offizielles Release-Binary von GitLab, MIT; amd64 und arm64; SHA256 gegen die SHA256SUMS des Releases geprüft). P2P 8339, RPC 8342 (intern).
- Stratum V1, SHA256d. Pool-Ports: Dashboard 8784, Stratum 9880.
- Blockvorlage mit `rules: ["segwit"]` (ohne die Regel antwortet die Node mit Fehler -8), Coinbase mit Auszahlung **und** Witness-Commitment. Keine Pflichtausgaben an Dritte (gemessen).
- 8 Nachkommastellen (1 BCH2 = 100.000.000 Satoshi).
- Adressen: CashAddr `bitcoincashii:` (Hauptnetz, gemessen), `bchiitest:` (Test, gemessen), `bchreg:` (Regtest, gemessen). Die Node erzeugt nur CashAddr (Typen legacy, p2sh-segwit und bech32 liefern Fehler -5). Alte Base58-Adressen akzeptiert der Pool, deren Versionsbytes sind **nicht gemessen**. Token-Adressen und Adressen anderer Coins werden abgelehnt.
- Dashboard: Kopf „DeepDance Bitcoin Cash II Solo Node“, SHA-256-Hinweis, Projekt-Reiter, Spendenzeile, zweisprachig (DE/EN).
- Geprüft: 607 Python- und 66 Frontend-Tests, 15 Browser-Tests; **im GitHub-Lauf gegen die echte Node v27.0.4 im Regtest** fand der Pool 3 Blöcke, die die Node annahm (Workflow „Regtest gegen echte Node“). **Nicht geprüft:** Mainnet-Blockbau, Raspberry Pi 5, Umbrel/5tratumOS, echter Blockfund mit einem Miner.
