# Guestbook Capstone

Сервис гостевой книги с полноценным CI/CD конвейером, версионированием образов в `ghcr.io` и поддержкой безопасного отката.

## Быстрый старт
```bash
cp .env.example .env
docker compose up -d --build
curl http://localhost:8000/health
```

Аварийные инструкции и откат описаны в [RUNBOOK.md](./RUNBOOK.md).
