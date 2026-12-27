FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONIOENCODING=utf-8 \
    UV_LINK_MODE=copy

WORKDIR /app

# Instala primero dependencias fijadas para aprovechar caché de capas
COPY pyproject.toml uv.lock .python-version README.md ./
COPY etl ./etl
COPY modelos ./modelos
COPY api ./api
COPY herramientas ./herramientas

RUN uv sync --frozen --dev

# Copia configuración, resultados versionados y pruebas
COPY config ./config
COPY datos ./datos
COPY resultados ./resultados
COPY api-estatica ./api-estatica
COPY tests ./tests

CMD ["uv", "run", "pytest", "-v"]
