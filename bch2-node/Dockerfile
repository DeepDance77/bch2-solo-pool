# Bitcoin Cash II Core (BCH2 Core, MIT), offizielles Release-Binary von GitLab (gitlab.com/bitcoincashii/bitcoincashII-core).
# GEMESSEN (GitHub-Lauf): das aarch64-Binary ist dynamisch gegen libc/libm/libpthread/libgcc_s gelinkt, ohne jemalloc, 64-KB-Segmentausrichtung
# (laeuft damit auf Raspberry Pi 5 mit 16-KB-Seiten). Auf dem Pi selbst NOCH NICHT geprueft.
# URL und SHA256 sind PFLICHT-Build-Argumente (siehe bch2-node/versions.env). Falsche Pruefsumme = Abbruch.
FROM debian:bookworm-slim

ARG TARGETARCH
ARG BCH2_URL_AMD64
ARG BCH2_URL_ARM64
ARG BCH2_SHA256_AMD64
ARG BCH2_SHA256_ARM64

RUN set -eux; \
    apt-get update; \
    apt-get install -y --no-install-recommends ca-certificates curl tini openssl libatomic1; \
    case "${TARGETARCH}" in \
      amd64) url="${BCH2_URL_AMD64}"; sum="${BCH2_SHA256_AMD64}" ;; \
      arm64) url="${BCH2_URL_ARM64}"; sum="${BCH2_SHA256_ARM64}" ;; \
      *) echo "Unsupported TARGETARCH=${TARGETARCH}" >&2; exit 1 ;; \
    esac; \
    test -n "${url}" && test -n "${sum}"; \
    curl -fsSL "${url}" -o /tmp/bch2.tgz; \
    echo "${sum}  /tmp/bch2.tgz" | sha256sum -c -; \
    mkdir -p /opt/bch2; \
    tar -xzf /tmp/bch2.tgz -C /opt/bch2; \
    rm -f /tmp/bch2.tgz; \
    for pair in bitcoincashIId:bitcoind bitcoincashII-cli:bitcoin-cli; do \
      real="${pair%%:*}"; link="${pair##*:}"; \
      p="$(find /opt/bch2 -type f -name "$real" | head -n 1)"; \
      test -n "$p"; \
      ln -sf "$p" "/usr/local/bin/$link"; \
    done; \
    (ldd /usr/local/bin/bitcoind | grep -i "not found" && exit 1 || true); \
    apt-get purge -y curl; apt-get autoremove -y; \
    rm -rf /var/lib/apt/lists/*

# Gleiche UID/GID in allen Containern, damit /secrets (0600) gemeinsam lesbar ist.
RUN groupadd -g 1500 bch2 && useradd -u 1500 -g 1500 -m bch2 \
    && mkdir -p /data /secrets && chown 1500:1500 /data /secrets

COPY --chmod=0755 entrypoint.sh /usr/local/bin/entrypoint.sh
COPY --chmod=0755 healthcheck.sh /usr/local/bin/healthcheck.sh

USER bch2
VOLUME ["/data", "/secrets"]
# P2P 8339 (Mainnet). RPC 8342 wird NIE veroeffentlicht.
EXPOSE 8339
HEALTHCHECK --interval=60s --timeout=20s --start-period=600s --retries=5 CMD ["/usr/local/bin/healthcheck.sh"]
ENTRYPOINT ["/usr/bin/tini", "--", "/usr/local/bin/entrypoint.sh"]
