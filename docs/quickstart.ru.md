# Быстрый старт

Семь навыков Game Design помогают агенту проектировать игровые правила.
Можно разобрать один манёвр, проверить, хватит ли игроку подсказок,
или перенести головоломку на другой язык и экран.

[Установка](#установка-из-github) · [Первая задача](#первая-задача) · [Запуск East Gate](#отдельный-исполняемый-пример) · [Все навыки](../README.md#choose-a-skill)

## Установка из GitHub

**Для игрового проекта** понадобятся Node.js и Git. В каталоге игры выполните
команду и выберите клиент. Установите все семь навыков вместе, чтобы ссылки
между ними работали.

```sh
npx skills add Muratovnik/gamedesign-skills --skill "*"
```

В [основном README](../README.md#install) есть отдельные команды для Codex,
Claude Code, Gemini CLI, Cursor, GitHub Copilot, OpenCode, Antigravity, Cline
и Windsurf. Если клиенты читают одну и ту же папку `.agents/skills/`, хватит
одной установки. Список проверьте командой `npx skills list`.

<details>
<summary><strong>Codex и Claude Code</strong> · Установка плагина вместо копирования навыков</summary>

**Codex** · Добавьте каталог плагинов, откройте `/plugins` в Codex и установите
**Game Design** из `game-design-source`.

```sh
codex plugin marketplace add Muratovnik/gamedesign-skills
```

Для установки из терминала после добавления каталога выполните
`codex plugin add game-design@game-design-source`.

**Claude Code** · Запустите команды из папки игры. Плагин будет доступен
вам в этом проекте.

```sh
claude plugin marketplace add Muratovnik/gamedesign-skills --scope local
claude plugin install game-design@game-design-source --scope local
```

[Проверка установки и обновление](installation.md) · [Совместимость](compatibility.md)

</details>

<details>
<summary><strong>Gemini и Claude в браузере</strong> · Попробовать один навык</summary>

Распакуйте [исходный архив](https://github.com/Muratovnik/gamedesign-skills/releases/latest)
и найдите в нём `game-design/skills/gameplay-design/`. Для первой задачи
достаточно этой папки.

- В [Gemini](https://support.google.com/gemini/answer/17094296?hl=ru) выберите
  **Customize → Skills → Create → Upload** и загрузите папку с `SKILL.md` в корне.
- В [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
  упакуйте папку `gameplay-design` в ZIP и загрузите его через **Plugins → Add → Upload plugin**.

При такой загрузке ссылки на соседние навыки недоступны. Для комплексной
задачи установите весь набор или [работайте с исходниками](#работа-с-исходниками-без-установки).

</details>

## Первая задача

Откройте новую сессию. Для этого примера файлы игры не нужны.

> Используй `gameplay-design`. Противник готовит удар 0,6 секунды и поражает
> одну клетку. Предупреждение появляется за 0,1 секунды до удара, а на уход
> с клетки нужно 0,2 секунды. Сохрани скорость атаки. Когда показать
> предупреждение? Приведи пример успешного уклонения и пример опоздания.
> Код не меняй.

Сейчас игрок не успеет уйти даже при мгновенной реакции. Если показать
предупреждение через **0,3 секунды** после начала атаки, получится проверить
два случая.

| Начало уклонения | Игрок покидает клетку | Результат в 0,60 с |
| --- | --- | --- |
| 0,35 с | 0,55 с | Уклонение удалось |
| 0,45 с | 0,65 с | Удар попал в цель |

На реакцию остаётся всего 0,1 секунды. Хватает ли этого, стоит проверить
с игроками. Для своей игры передайте агенту текущие правила и уточните,
какие из них можно менять.

## Работа с исходниками без установки

Скачайте [исходный архив](https://github.com/Muratovnik/gamedesign-skills/releases/latest)
или клонируйте репозиторий. Передайте агенту путь к файлам пакета и вашей игры.
Попросите прочитать нужный `skills/<name>/SKILL.md` и связанные материалы.
Для этого не нужны Python и регистрация плагина.

## Отдельный исполняемый пример

[East Gate](../examples/adaptation/README.md) — игровая загадка на двух
языках. В английском варианте первые буквы четырёх строк образуют EAST.
В русском нужно собрать шесть строк, а на экране видна только одна.
Игрок может закрепить строки в блокноте и сам прочесть ответ.

Для запуска нужен Python 3.11 или новее. Выполните в Bash из корня пакета `game-design/`.

```bash
mkdir -p tmp
python3 examples/adaptation/consumer.py \
  --artifact examples/adaptation/fixtures/east-gate-ru.json \
  --expect-revision east-gate-ru-2 \
  --pin 1 --pin 2 --pin 3 --pin 4 --pin 5 --pin 6 \
  --choose east \
  --output tmp/east-gate-result.json
```

Успешный результат содержит `status: executed` и `gate: open`. Файл
`tmp/east-gate-result.json` должен быть новым. При повторном запуске укажите другое имя. Команды для Windows PowerShell и сценарии неверного
направления или повреждённого содержимого приведены в
[руководстве East Gate](../examples/adaptation/README.md#run-the-example).

## Assay для задач, которым он нужен

Общие методы исследования и инженерии поддерживаются отдельно в Assay.
Game Design проверяет исходники Assay 0.52.0 и 0.17.2 по точным ревизиям.
Когда конкретной задаче нужен внешний метод, откройте
[контракт потребителя и Assay](../skills/game-design/references/consumer-and-assay-contract.md)
и сверьте ревизию разрешённого источника и условия `--provider-state enabled`.

Для других примеров — Godot, матрицы стратегий,
[Ink](../examples/ink-episode/README.md) и
[glTF/GLB](../examples/gltf-artifacts/README.md) — см.
[путеводитель](examples.md). Их зависимости подготавливаются по необходимости.
