# Runbook: Эксплуатация и откат

## Проверка состояния и логи
```bash
docker compose ps
docker compose logs -f --tail=100 app
```

## Откат (Rollback) на предыдущую версию
1. В `.env` укажите предыдущий тег: `APP_IMAGE=ghcr.io/Alex19a/guestbook-capstone:0.1.0`
2. Перезапустите приложение:
```bash
docker compose pull app && docker compose up -d app
```
