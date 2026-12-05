# Правила работы в репозитории

## 1. Именование веток
В `main` напрямую не пушим — все изменения идут только через Pull Request.
- `feature/FR-XXX-slug` — новая функциональность (например, `feature/FR-012-submit-application`)
- `bugfix/FR-XXX-slug` — исправление бага в FR
- `test/FR-XXX-slug` — добавление тестов по FR
- `refactor/slug` — рефакторинг
- `chore/slug` — инфраструктура и настройки
- `docs/slug` — документация

Создание новой ветки от актуального `main`:
```bash
git checkout main && git pull && git checkout -b feature/FR-001-tournaments-list
```

## 2. Формат коммитов (Conventional Commits + FR/NFR)
Формат: `<type>(<FR-or-NFR>): <краткое описание в императиве>` (до 72 символов, без точки в конце).
- `feat(FR-012): add tournament application form` (FR обязателен)
- `fix(FR-012): reject application on completed tournament` (FR обязателен)
- `test(FR-012): add test for duplicate application` (FR обязателен)
- `security(NFR-002): parameterize filter query` (NFR обязателен)
- `perf(NFR-010): add index on tournaments status` (NFR обязателен)
- `chore: update ruff config` (без скобок)
- `docs: update contributing guide` (без скобок)
- `refactor: extract filter builder` (без скобок)

## 3. Проверка и отправка Pull Request
Перед отправкой убедитесь, что проходят линтер и тесты:
```bash
ruff check .
PYTHONPATH=. pytest
```

Отправка ветки и создание PR одной командой:
```bash
git add .
git commit -m "feat(FR-XXX): краткое описание"
git push -u origin HEAD
gh pr create --fill
```
После открытия PR: минимум 1 ревью (approve) от участника группы и зелёный статус CI перед слиянием (Squash and merge).
