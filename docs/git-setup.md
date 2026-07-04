# Настройка Git и рабочий процесс

## Первичная настройка

```bash
git init
git add .
git commit -m "Инициализация проекта"
git remote add origin https://github.com/<команда>/mini-analyzer.git
git push -u origin main
```

## Рабочий процесс (GitHub flow)

1. Под каждую задачу — своя ветка:
   ```bash
   git checkout -b feature-analyze
   ```
2. Делаем коммиты:
   ```bash
   git add src/ tests/
   git commit -m "Реализация analyze с тестами"
   ```
3. Отправляем ветку и открываем pull request:
   ```bash
   git push origin feature-analyze
   ```
4. На GitHub автоматически запускается CI (линтер + тесты).
5. После код-ревью и «зелёного» CI ветка сливается в `main`.

## Полезные команды

```bash
git status                 # что изменилось
git log --oneline          # история коммитов
git merge feature-analyze  # влить ветку
git pull                   # забрать изменения товарищей
```
