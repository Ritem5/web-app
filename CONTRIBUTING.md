# Правила работы в репозитории

## 1. Ветки
- В `main` напрямую не пушим — все изменения идут через Pull Request.
- Под каждую задачу создаём отдельную ветку от актуального `main`:
  `git checkout main && git pull && git checkout -b feature/название-задачи`

## 2. Проверка перед отправкой
Перед коммитом убедитесь, что код проходит линтер и тесты:
- `ruff check .`
- `PYTHONPATH=. pytest`

## 3. Создание Pull Request одной командой
1. `git add .`
2. `git commit -m "feat: краткое описание"`
3. `git push -u origin HEAD`
4. `gh pr create --fill`
