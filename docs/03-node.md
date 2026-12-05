# Node-Container (Bitcoin Cash II Core, BCH2 Core)

Stand: Die Node (BCH2 Core 29.2.0, x86_64) wurde im Regtest gestartet und der Pool hat dort drei Blöcke gefunden, die sie angenommen hat. Der **Docker-Container wurde nicht gebaut**, die arm64-Version wurde **nicht gestartet**.

| Datei | Zweck |
|---|---|
| `bch2-node/Dockerfile` | Lädt das offizielle BCH2 Core-Release-Binary (amd64/arm64), prüft die SHA256, Healthcheck |
| `bch2-node/versions.env` | URLs und SHA256 der Binaries (selbst berechnet; die signierte Prüfsummen-Datei war nicht erreichbar, Signatur nicht geprüft) |
| `bch2-node/entrypoint.sh` | Erzeugt RPC-Zugangsdaten, schreibt `bitcoin.conf` (nur `rpcauth`-Hash), startet `bitcoind` |
| `bch2-node/healthcheck.sh` | Gesund, wenn RPC antwortet; Warmup gilt als gesund |

## Sicherheit
- Zufälliges RPC-Passwort, nur in `/secrets/node-rpc.env` (0600); `bitcoin.conf` enthält nur den gesalzenen Hash.
- Wallet abgeschaltet (`disablewallet=1`): keine privaten Schlüssel auf der Node.
- RPC-Port 8342 wird nie veröffentlicht. Veröffentlicht wird nur P2P 8339.

## Einstellungen
`BCH2_NETWORK` (main/test/regtest), `DBCACHE_MB`, `MAX_CONNECTIONS`, `PRUNE_MB` (0 = aus, sonst mindestens 550), `RPC_ALLOW_IP`.

## Offizielles Binary auf dem Raspberry Pi 5
Das offizielle eCash-arm64-Binary enthält `jemalloc` für 4-KB-Speicherseiten und bricht auf dem Pi 5 (16-KB-Seiten) ab. Beim BCH2 Core-aarch64-Binary habe ich geprüft: **kein jemalloc**, Bibliotheken statisch eingebunden, Segmentausrichtung 64 KB. Daher sollte es laufen. **Ob es auf dem Pi wirklich startet, ist nicht getestet.** Das Image installiert zusätzlich `libatomic1`, das das Binary braucht.

## Verhalten der Node, im Regtest gemessen
- `getblocktemplate` verlangt **auch im Regtest mindestens einen Peer** (Fehler -9 „not connected“). Die Tests starten deshalb zwei verbundene Regtest-Nodes.
- Die Blockvorlage enthält keine Pflichtausgaben (kein `coinbasetxn`), nur `coinbasevalue`.
- Neue Version 29.2.0: Die Option `-excessiveblocksize` wurde entfernt; die Node startet nicht, wenn sie gesetzt ist. Der Pool setzt sie nicht.
