# Модули для Custom 2.0

В Standard всё уже включено. Для Custom скопируйте нужные ссылки из таблицы в **Настройка → Модули → +**. В режиме редактирования перетаскивайте строки за три полоски. Расположите их сверху вниз по номеру, 99 последним. Не смешивайте версии.

| Модуль · прямая ссылка | Сервисы | Политика |
|---|---|---|
| [11-government.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/11-government.conf) | Госуслуги и ТДМ | DIRECT |
| [12-banks-payments.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/12-banks-payments.conf) | Банки и СБП | DIRECT |
| [13-health.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/13-health.conf) | Медицина, аптеки и стоматология | DIRECT |
| [14-telecom.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/14-telecom.conf) | Связь и МТС | DIRECT |
| [15-retail.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/15-retail.conf) | Магазины и доставка | DIRECT |
| [16-transport.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/16-transport.conf) | Транспорт | DIRECT |
| [17-education-work.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/17-education-work.conf) | Учёба и работа | DIRECT |
| [18-media.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/18-media.conf) | Российские медиасервисы | DIRECT |
| [20-vk.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/20-vk.conf) | VK и Mail.ru | DIRECT |
| [21-yandex.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/21-yandex.conf) | Яндекс и Кинопоиск | DIRECT |
| [30-social-messaging.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/30-social-messaging.conf) | Соцсети и мессенджеры | PROXY |
| [40-ai-services.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/40-ai-services.conf) | ИИ | PROXY |
| [41-apple.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/41-apple.conf) | Apple и iCloud | Apple |
| [42-github.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/42-github.conf) | GitHub и Copilot | GitHub |
| [43-developer.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/43-developer.conf) | Разработка | PROXY |
| [50-streaming.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/50-streaming.conf) | Стриминг | PROXY |
| [60-privacy.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/60-privacy.conf) | Приватность и почта | PROXY |
| [61-crypto.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/61-crypto.conf) | Криптовалюты | PROXY |
| [99-geo-ru.conf](https://raw.githubusercontent.com/Rick137c1990/shadowrocket-rules-ru/main/shadowrocket/modules/v2/99-geo-ru.conf) | Домены .ru, .su, .рф и GeoIP RU | DIRECT |

Группы 41 и 42 используют селекторы из Custom. Для прямого доступа выберите DIRECT в группе. Отключение модуля возвращает обычную обработку, включая FINAL,PROXY. Модуль 99 охватывает российские домены и IP даже при выключенных узких исключениях. Включение только отдельных модулей ограничивает их действие указанными сервисами.

[На главную](../README.ru.md)
