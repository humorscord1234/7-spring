# Запуск скриптов для обработки страниц

За основу была взята вселенная Star Wars.
ссылки перечислены в [файле ссылок](../app/knowledge_base/urls.txt).

Для запукаскриптов необходимо установить менеджер пакетов `uv`:

```bash
pip install uv
```

После этого надо установить зависимости проекта:

```bash
uv run install
```

После установки зависимостей нужно запустить скрипт [download_and_clean](../app/scripts/download_and_clean.py), который скачает страницы по ссылкам и очистит их от лишних тегов, оставив только текст.:

```bash
uv run python scripts/download_and_clean.py
```

Этот скрипт скачает оригиналы страниц и очистит их от лишних тегов, оставив только текст. Файлы будут сохранены в папке [raw](../app/knowledge_base/raw).

Для замены терминов в тексте страниц используется скрипт [replace_terms](../app/scripts/replace_terms.py). Он заменяет ключевые слова на заданные в словаре. Словарь замен хранится в файле [terms_map.py](../app/scripts/terms_map.py).

```bash
uv run python scripts/replace_terms.py
```

В результате измененные документы будут сохранены в папке [processed](../app/knowledge_base/processed).
