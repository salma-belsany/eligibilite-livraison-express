FROM python:3.13-slim

# Éviter la création de fichiers .pyc et activer les logs Python
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /app

# Installer les dépendances
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copier le code et les artefacts
COPY app/ ./app/
COPY artifacts/ ./artifacts/

# Créer un utilisateur sans privilèges root
RUN useradd --create-home appuser \
    && chown -R appuser:appuser /app

USER appuser

# Port utilisé par FastAPI
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]