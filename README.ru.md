<p align="center">
  <a href="README.md">English</a> | <strong>Русский</strong>
</p>

<h1 align="center">MCPO Control Panel</h1>

<p align="center">
  <strong>Визуальная панель управления для <a href="https://github.com/open-webui/mcpo">mcpo</a> (MCP-to-OpenAPI Proxy): добавляй серверы, смотри живые инструменты и держи прокси на ногах без ручной правки JSON.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-0.2.0-2563eb?style=flat-square" alt="Версия 0.2.0">
  <img src="https://img.shields.io/badge/python-3.11%2B-3776ab?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/docker-ready-2496ed?style=flat-square&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/air--gapped-offline%20ready-10b981?style=flat-square" alt="Полностью офлайн">
  <img src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" alt="Лицензия MIT">
  <a href="https://deepwiki.com/daswer123/mcpo-control-panel"><img src="https://img.shields.io/badge/DeepWiki-docs-0ea5e9?style=flat-square" alt="DeepWiki"></a>
</p>

<p align="center">
  <img src="docs/assets/dashboard.png" alt="Главный экран MCPO Control Panel" width="100%">
</p>

---

| | | |
| :--- | :--- | :--- |
| **[Управление в один клик](#управление-в-один-клик)**<br>Включай и отключай MCP-серверы, собирай конфигурацию и перезапускай `mcpo` одной кнопкой. | **[Умный массовый импорт JSON](#умный-массовый-импорт-json)**<br>Вставь готовый JSON из Claude или Cursor — панель сначала покажет разбор и конфликты, а потом добавит. | **[Два режима: база или свой JSON](#два-режима-база-или-свой-json)**<br>Управляй серверами через форму или переключись в ручной режим и редактируй JSON напрямую в браузере. |
| **[Работа без интернета](#работа-без-интернета)**<br>Ни одного внешнего CDN: все стили, шрифты, HTMX и проверочный эхо-сервер уже внутри пакета и образа. | **[Самолечение без ложных обрывов](#самолечение-без-ложных-обрывов)**<br>Проверка доступности с окном прогрева ждёт запуска медленных MCP-серверов, прежде чем вмешиваться. | **[Быстрый старт](#быстрый-старт)**<br>Запуск за 30 секунд через Docker Compose, `uv` или `pip`. |

---

## Управление в один клик

Когда управляешь `mcpo` руками, каждая мелочь превращается в рутину: поправить JSON, не забыть запятую, перезапустить процесс по SSH, проверить в логах, почему отвалился один из серверов.

MCPO Control Panel собирает всё это на одном экране:

| Было (ручной `mcpo`) | Стало с MCPO Control Panel |
| :--- | :--- |
| Ручная правка JSON и риск уронить запуск лишней запятой | Переключение серверов `stdio`, `sse` и `streamable_http` тумблером |
| Перезапуск процесса из терминала после каждого изменения | Кнопка **Apply & Restart** сама пересобирает файл и перезапускает `mcpo` |
| Ручная переделка `cmd /c npx ...` между Windows и Linux | Автоочистка Windows-обёрток при импорте и выгрузка готовой конфигурации под Windows |
| Гадание, какие OpenAPI-ручки реально поднялись | Вкладка **Available Tools** с живыми методами и копированием базового URL в один клик |

---

## Умный массовый импорт JSON

Уже есть `claude_desktop_config.json` или подборка MCP-серверов? Просто вставь JSON на странице **Add Servers**.

Импорт понимает `{"mcpServers": {...}}`, плоский словарь «имя → настройки», одиночный объект и список — и работает в **два безопасных шага**:

1. **Анализ** — раскладывает серверы по полкам: новые и готовые к добавлению, уже существующие в базе и записи с ошибками.
2. **Подтверждение** — добавляет только проверенные новые серверы и автоматически убирает Windows-обёртки (`cmd /c npx -y ...` → `npx ...`).

<p align="center">
  <img src="docs/assets/add-servers.png" alt="Добавление серверов и массовый импорт JSON" width="100%">
</p>

---

## Два режима: база или свой JSON

Нужны нестандартные поля вроде `alwaysAllow`, `autoApprove` или экспериментальные параметры?

Включи **Manual Configuration Mode** прямо на главной странице. Панель откроет встроенный редактор JSON с проверкой синтаксиса, перезагрузкой с диска, копированием, сбросом и скачиванием — и больше не будет перезаписывать твой файл при перезапуске. В любой момент можно вернуться в автоматический режим.

---

## Работа без интернета

Панель готова к закрытым корпоративным сетям и полностью изолированным контурам:

* **Ноль внешних CDN** — Materialize CSS/JS, шрифт Material Icons и HTMX вшиты локально.
* **Автономная проверка доступности** — пакет `echo-mcp-server-for-testing` предустановлен сразу в зависимостях и Docker-образе и запускается локально без обращений `uvx` в сеть.
* **Работа за обратным прокси** — поддержка заголовков `X-Forwarded-Proto` и `X-Forwarded-Host` и настраиваемый `root_path` для размещения по подпути (например, `https://example.com/mcpmanager/`).

---

## Всё привычное уже на месте

Без лишней воды — базовые удобства, которые просто работают из коробки:

| | | | |
| :--- | :--- | :--- | :--- |
| Живой просмотр логов `mcpo` | Настраиваемое автообновление логов | Прямые ссылки на Swagger UI | Защита Bearer API-ключом |
| Свой публичный базовый URL | Выгрузка конфигурации для Windows | Хранение в SQLite без настройки | Адаптивная вёрстка под мобильные |

---

## Самолечение без ложных обрывов

Фоновый контроль проверяет, что `mcpo` реально отвечает на запросы, а не просто висит мёртвым процессом.

* **Окно прогрева при старте (`Startup Grace Period`)** — по умолчанию `60` секунд (меняется в настройках или через переменную `MCPO_STARTUP_GRACE_PERIOD_SECONDS`). Даёт медленным MCP-серверам спокойно подключиться до первой проверки и исключает преждевременные перезапуски по `SIGTERM`.
* **Гибкие пороги** — интервал проверки, число неудачных попыток до перезапуска, пауза между попытками и сам автоперезапуск настраиваются на странице **MCPO Settings**.

<p align="center">
  <img src="docs/assets/settings.png" alt="Настройки MCPO и контроля доступности" width="100%">
</p>

---

## Быстрый старт

### Вариант 1: Docker Compose (рекомендуется)

```bash
git clone https://github.com/daswer123/mcpo-control-panel.git
cd mcpo-control-panel
docker compose up -d --build
```

Открой в браузере **`http://localhost:8083/ui`**. Все данные (база SQLite, настройки, сгенерированная конфигурация и логи) сохраняются в папке `./data`.

Либо используй готовый образ с Docker Hub:

```bash
docker pull daswer123/mcpo-control-panel:latest
```

### Вариант 2: `uv` или `pip` (Python 3.11+)

```bash
# Через uv (быстрее всего)
uv pip install mcpo-control-panel

# Или через pip
pip install mcpo-control-panel
```

Запуск панели:

```bash
mcpo-control-panel --host 0.0.0.0 --port 8083 --config-dir ./data
# или
python -m mcpo_control_panel --host 0.0.0.0 --port 8083 --config-dir ./data
```

### Вариант 3: Пробный запуск без установки через `uvx`

```bash
uvx --with mcpo-control-panel python -m mcpo_control_panel --host 127.0.0.1 --port 8083
```

---

## Параметры запуска и переменные окружения

| Флаг CLI | Переменная окружения | По умолчанию | Назначение |
| :--- | :--- | :--- | :--- |
| `--host` | `MCPO_MANAGER_HOST` | `127.0.0.1` | Адрес прослушивания (`0.0.0.0` в Docker) |
| `--port` | `MCPO_MANAGER_PORT` | `8083` | Порт веб-интерфейса и API панели |
| `--workers` | `MCPO_MANAGER_WORKERS` | `1` | Число воркеров Uvicorn |
| `--config-dir` | `MCPO_MANAGER_DATA_DIR` | `~/.mcpo_manager_data` | Папка для базы SQLite, настроек, конфигов и логов |
| `--reload` | — | `false` | Автоперезагрузка для локальной разработки |
| — | `MCPO_STARTUP_GRACE_PERIOD_SECONDS` | `60` | Пауза после старта `mcpo` до начала проверок доступности |
| — | `MCPO_MANAGER_DB_ECHO` | `false` | Вывод SQL-запросов SQLAlchemy в лог |

Готовый шаблон переменных лежит в [`.env.example`](.env.example).

### Настройка за обратным прокси

Если панель работает за Nginx, Traefik или Caddy по HTTPS:
1. Пробрасывай заголовки `X-Forwarded-Proto` (`https`) и `X-Forwarded-Host`.
2. Если панель открывается по подпути (например, `/mcpmanager`), укажи `"root_path": "/mcpmanager"` в `mcpo_manager_settings.json`.

---

## Лицензия

Проект распространяется под лицензией [MIT](LICENSE).
