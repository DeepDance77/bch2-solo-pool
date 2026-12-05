# Coinbase und Auszahladresse (Bitcoin Cash II)

## Auszahladresse
CashAddr `bitcoincashii:q…` (P2PKH) oder `bitcoincashii:p…` (P2SH); Test `bchiitest:`, Regtest `bchreg:` (alle drei Präfixe an der Node v27.0.4 gemessen). Alte Base58-Adressen werden akzeptiert, ihre Versionsbytes sind ungemessen; die Node selbst erzeugt nur CashAddr. Token-fähige Adressen (beginnen mit `z`/`r`) und Adressen anderer Coins (z. B. `ecash:`) werden abgelehnt. CashAddr-Prüfsumme und Kodierung sind gegen die Testvektoren der CashAddr-Spezifikation geprüft. Die Node-Gegenprobe (`validateaddress` liefert dasselbe Script) ist im Regtest geprüft, im Hauptnetz an einer Beispieladresse gemessen.

Im Miner trägst du den Benutzernamen am besten **ohne** `bitcoincashii:` ein: `qq…xyz.worker1`.

## Coinbase-Aufbau
Transaktionsversion 2, ein Input (BIP34-Höhe, Pool-Tag `/bch2-solo/`, Extranonce), zwei Outputs: **dein Anteil = der ganze `coinbasevalue`** (Subvention plus Gebühren) und das Witness-Commitment (Wert 0); die Coinbase steht mit Witness im Block (Segwit ist ab Block 0 aktiv).

## Keine Pflicht-Outputs
Gemessen an Core 27.0.4: Die Coinbase eines Blocks hat nur die Auszahlung und das Witness-Commitment. Das Dashboard zeigt „Dein Anteil bei einem Blockfund“ gleich der gesamten Belohnung. Falls ein künftiges Netz-Upgrade Pflichtausgaben einführt, erkennt der Pool das an `coinbasetxn` in der Vorlage und baut dann **keinen** Block, statt einen ungültigen zu bauen.

## Gemessen und angenommen
- Gemessen (Core 27.0.4, Regtest, GitHub-Lauf): Block mit Pool-Coinbase (Tx-Version 2, Auszahlung + Witness-Commitment) wird von der Node angenommen und in die Kette aufgenommen.
- Ungeprüft: Reife 100 Blöcke auf Mainnet (Konsensregel der Node, im Regtest nicht ausgewertet).
Ein Block gilt erst als „funktioniert“, wenn `mainnet_proposal_check.py` und danach ein echter Fund bestätigt sind.
