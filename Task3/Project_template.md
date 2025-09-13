# Индексирование knowledge_base

**Модель эмбеддингов:** sentence-transformers/all-MiniLM-L6-v2
**Размер эмбеддингов:** 384
**VectorStore:** ChromaDB
**Исходная база:** `app/knowledge_base/processed/` (30+ документов)
**Чанк:** 500 символов, overlap 100 символов
**Количество чанков:** 9709
**Время сборки индекса:** `Сборка индекса завершена за 31.47 секунд`

## Скрипты

- `app/scripts/build_index.py` — сборка и сохранение индекса
- `app/scripts/query_index.py` — пример RAG-запроса и вывода фрагментов

## Сборка индекса

```bash
uv run python scripts/build_index.py
```

все необходимые файлы будут сохранены в `app/index/`.

## Пример запроса

```bash
uv run python scripts/query_index.py
```

будет выполнен запрос "черт рогатый" к индексу и выведено 5 фрагментов, которые содержат этот запрос.
