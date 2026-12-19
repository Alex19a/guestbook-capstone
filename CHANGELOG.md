# Changelog

## - 2026-12-19
### Added
- Добавлено поле `created_at` в таблицу `messages` (обратно совместимое изменение).
- Обновлена версия ответа в `/health`.

## - 2026-12-19
### Added
- Базовый REST API на FastAPI (`GET /health`, `GET /messages`, `POST /messages`).
- Конфигурация через `pydantic-settings`, упаковка в Docker + `compose.yaml`.
- Настроен CI/CD пайплайн в GitHub Actions с публикацией в `ghcr.io`.
