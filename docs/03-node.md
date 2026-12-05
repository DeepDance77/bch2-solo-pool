# Node-Container (Bitcoin Cash II Core, BCH2 Core)

Stand: Die Node (Bitcoin Cash II Core 27.0.4, x86_64) wurde im GitHub-Lauf im Regtest gestartet und der Pool hat dort drei Blöcke gefunden, die sie angenommen hat. Die arm64-Version wurde **nicht gestartet**.

| Datei | Zweck |
|---|---|
| `bch2-node/Dockerfile` | Lädt das offizielle BCH2 Core-Release-Binary (amd64/arm64), prüft die SHA256, Healthcheck |
| `bch2-node/versions.env` | URLs und SHA256 der Binaries (berechnet und mit der SHA256SUMS des Releases verglichen; Signatur nicht geprüft) |
| `bch2-node/entrypoint.sh` | Erzeugt RPC-Zugangsdaten, schreibt `bitcoin.conf` (nur `rpcauth`-Hash), startet `bitcoind` |
| `bch2-node/healthcheck.sh` | Gesund, wenn RPC antwortet; Warmup gilt als gesund |

## Sicherheit
- Zufälliges RPC-Passwort, nur in `/secrets/node-rpc.env` (0600); `bitcoin.conf` enthält nur den gesalzenen Hash.
- Wallet abgeschaltet (`disablewallet=1`): keine privaten Schlüssel auf der Node.
- RPC-Port 8342 wird nie veröffentlicht. Veröffentlicht wird nur P2P 8339.

## Einstellungen
`BCH2_NETWORK` (main/test/regtest), `DBCACHE_MB`, `MAX_CONNECTIONS`, `PRUNE_MB` (0 = aus, sonst mindestens 550), `RPC_ALLOW_IP`.

## Offizielles Binary auf dem Raspberry Pi 5
Quelle ist GitLab (`gitlab.com/bitcoincashII/bitcoincashII-core`); das frühere GitHub-Repo ist nicht mehr erreichbar. Das aarch64-Binary habe ich geprüft: dynamisch gegen libc, libm, libpthread, libgcc_s gelinkt, **kein jemalloc**, Segmentausrichtung 64 KB (passt zu den 16-KB-Seiten des Pi 5), benötigt glibc 2.27 (Debian bookworm hat 2.36). **Ob es auf dem Pi wirklich startet, ist nicht getestet.**

## Verhalten der Node, im Regtest gemessen
- `getblocktemplate` verlangt **auch im Regtest mindestens einen Peer** (Fehler -9 „not connected“). Die Tests starten deshalb zwei verbundene Regtest-Nodes.
- `getblocktemplate` braucht `{"rules":["segwit"]}`, sonst Fehler -8. Die Vorlage enthält `default_witness_commitment`, keine Pflichtausgaben, `coinbasevalue` = Auszahlung.
- Programme heißen `bitcoincashIId` und `bitcoincashII-cli`; das Image legt sie als `bitcoind`/`bitcoin-cli` ab. Die Node läuft mit `-disablewallet`.
- Das Release v27.0.4 trägt den Hinweis „MANDATORY UPDATE“ (Kettenspaltung im April 2026): ältere Versionen nicht verwenden.
