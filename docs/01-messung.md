# Messung der Bitcoin-Cash-II-Node (v27.0.4)

Gemessen im GitHub-Actions-Lauf (Workflows „Probe“ und „Regtest gegen echte Node“ im Repository), mit dem offiziellen Release von GitLab.

| Punkt | Messwert |
|---|---|
| Quelle | `gitlab.com/bitcoincashII/bitcoincashII-core` (das frühere GitHub-Repo liefert 404) |
| Pakete | `bitcoincashII-27.0.4-linux64.tar.gz` (SHA256 `273f481d…2088c90`), `…-linux-aarch64.tar.gz` (`92edf30d…5f620`) |
| Programme | `bitcoincashIId`, `bitcoincashII-cli`, `bitcoincashII-tx`, `bitcoincashII-util`, `bitcoincashII-wallet` |
| Version | `/Bitcoin Cash II:27.0.4/`, Protokoll 70016 |
| `getblocktemplate` | nur mit `{"rules":["segwit"]}` (sonst Fehler -8); zwei verbundene Nodes nötig (sonst -9) |
| Vorlage | `version` 536870912, `rules` `["csv","!segwit"]`, `default_witness_commitment`, `coinbasevalue` 5000000000 im Regtest, keine Pflichtausgaben |
| Coinbase | Auszahlung + OP_RETURN-Witness-Commitment, Witness-Stack 32 Nullbytes |
| `getmininginfo` | `difficulty` und `networkhashps` als einzelne Zahlen |
| Adressen | Hauptnetz `bitcoincashii:q…`, Test `bchiitest:q…`, Regtest `bchreg:q…`; nur CashAddr (legacy, p2sh-segwit, bech32 liefern Fehler -5) |
| Hauptnetz-Genesis | `0000000028f062b221c1a8a5cf0244b1627315f7aa5b775b931cfec46dc17ceb` |
| aarch64-Binary | libc, libm, libpthread, libgcc_s; glibc 2.27; kein jemalloc; LOAD-Ausrichtung 64 KB |
| Start in `debian:bookworm-slim` | alle Bibliotheken gefunden (amd64) |

**Nicht gemessen:** Mainnet-Blockbau, Verhalten auf dem Raspberry Pi, Versionsbytes alter Base58-Adressen, spätere Netz-Upgrades.
