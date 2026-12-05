# a2_taxi

## Запуск стратегий ценообразования

Запускать из корня проекта (`a2_taxi`), активировав venv. Имя стратегии передаётся
через переменную окружения `PRICING_STRATEGY_NAME` (значение — ключ из `strategy_map`
в `core/pricing_check.py`; по умолчанию `default`).

PowerShell (синтаксис для одноразменной переменной, как в cmd.exe/bash, здесь не работает):

```powershell
$env:PRICING_STRATEGY_NAME = 'flat_rate'; python -m core.pricing_check   # 200.0
$env:PRICING_STRATEGY_NAME = 'default'; python -m core.pricing_check     # 202.7092656294364
```

Без переменной запускается стратегия по умолчанию:

```powershell
python -m core.pricing_check
```

Доступные стратегии:

| `PRICING_STRATEGY_NAME` | Класс | Расчёт |
|---|---|---|
| `default` | `DistanceBasedStrategy` | `distance × 100 + 200` (расстояние — гаверсинус, «по прямой») |
| `flat_rate` | `FlatRateStrategy` | фиксированные `200.0` |

Примечания:

- В `cmd.exe` вместо `$env:` — `set PRICING_STRATEGY_NAME=flat_rate&& python -m core.pricing_check`
  (пробел перед `&&` испортит значение); в Git Bash работает оригинальный POSIX-вариант
  `PRICING_STRATEGY_NAME=flat_rate python -m core.pricing_check`.
- `$env:` действует до конца сессии PowerShell. Убрать: `Remove-Item Env:\PRICING_STRATEGY_NAME`.
- Внутренние импорты пакета — с префиксом `core.`; запуск только как модуля
  (`python -m core.pricing_check`), запуск файла скриптом (`python core/pricing_check.py`)
  сломает их.
