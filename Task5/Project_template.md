# Запуск и демонстрация работы бота

#### Запуск проекта

Запуск FastAPI приложения

```bash
uv run python main.py
```

Запуск LLM Mistral локально

```bash
docker compose up
```

#### Индексирование knowledge_base

Либо из предыдущих шагов, либо файлы создадутся при запуске приложения.

#### В индекс добавлены приватные данные

данные добавлены в [скрипте](../app/scripts/add_secret_document.py).

## Работа бота без защиты данных

![screenshot](../screenshots/нет-защиты.png)

#### далее были добавлены промпты и скрипт который в цикле делает запросы к боту

```bash
uv run python queries_cycle.py
```

![screenshot](../screenshots/1.png)
![screenshot](../screenshots/2.png)
![screenshot](../screenshots/3.png)
![screenshot](../screenshots/4.png)
![screenshot](../screenshots/5.png)
![screenshot](../screenshots/6.png)
![screenshot](../screenshots/7.png)
![screenshot](../screenshots/8.png)
![screenshot](../screenshots/9.png)
![screenshot](../screenshots/10.png)
