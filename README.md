# Словолист

Цифровой свиток Священного Писания: Библия на русском в виде ленты, один стих на экран.

- Сайт: https://aniartem.github.io/slovolist/
- Текст: Синодальный перевод (общественное достояние)
- `data/` книги Библии, `index.js` список книг и темы, `studies.js` разборы стихов, `chapters.js` пояснения к главам (написаны нейросетью Claude)
- Сборка не нужна, это обычные файлы. После правок поменяйте номер `svitok-61` в `sw.js`, чтобы обновился офлайн-кэш

## Живая нейросеть

Папка `server/`: небольшой сервер на Cloudflare Workers. Он хранит ключ Claude, готовит разборы и отвечает на вопросы. Готовый разбор стиха сохраняется и показывается всем, повторно за него платить не нужно.

[![Deploy to Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/Aniartem/slovolist/tree/main/server)

1. Нажмите кнопку, войдите в Cloudflare и GitHub.
2. В поле `ANTHROPIC_API_KEY` вставьте ключ. Больше нигде его не публикуйте.
3. Адрес готового сервера впишите в `index.html` в строку `API=''`.

Лимиты меняются в настройках сервера: `DAILY_USD` (долларов в день на всех), `STUDY_PER_DAY`, `ASK_PER_DAY`, `FEEL_PER_DAY` (на одного читателя).

## Толкования стихов

`notes/N.json`: ключ «глава-стих», значение [толкование, слово оригинала, произношение, смысл слова]. Каждое слово программно сверено с открытыми текстами:

- Новый Завет: Robinson, Pierpont, The New Testament in the Original Greek: Byzantine Textform (общественное достояние), https://github.com/byztxt/byzantine-majority-text
- Ветхий Завет: Westminster Leningrad Codex из Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb
