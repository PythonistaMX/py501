# Imagen oficial de devcontainers/images (src/python, versión 3.3.4, variante 3.14-trixie),
# fijada por digest. Dependabot (ecosistema docker) propone las actualizaciones.
FROM mcr.microsoft.com/devcontainers/python:3-3.14-trixie@sha256:80dc8003934b4b734ae187a979a357a1985bf95e2ea2ec23ae39006679e5882f

# Parches de seguridad de Debian y GitPython corregido (la imagen trae 3.1.60).
RUN apt-get update \
    && export DEBIAN_FRONTEND=noninteractive \
    && apt-get upgrade -y --no-install-recommends \
    && apt-get clean && rm -rf /var/lib/apt/lists/* \
    && python -m pip install --no-cache-dir --upgrade pip "GitPython==3.2.1"
