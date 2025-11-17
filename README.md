Минимальный FastAPI‑сервис для учёта операционных инцидентов.

### Запуск

```bash
poetry install
poetry run uvicorn app.main:app --reload
```

По умолчанию используется SQLite (`incidents.db`). Менять строку подключения можно через переменную окружения `DATABASE_URL`.

### Эндпоинты

- `POST /incidents` — создать инцидент.
- `GET /incidents?status=in_progress` — получить список, опционально фильтровать по статусу.
- `PATCH /incidents/{id}/status` — обновить статус по идентификатору.

Пример тела запроса на создание:

```json
{
  "description": "Самокат #42 пропал с радаров",
  "source": "operator",
  "status": "in_progress"
}
```

