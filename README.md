<div align="center">

# ⚖️ kz-legal

**Юрист по праву Казахстана для вашего AI-ассистента**

Claude, Codex, ChatGPT и другие агенты отвечают по настоящему тексту закона РК и цитируют статью, а не пересказывают её по памяти.

[![version](https://img.shields.io/badge/version-0.3.0-0d1117?style=for-the-badge)](https://github.com/kaashyyn/kz-legal-skills/releases)
[![codes](https://img.shields.io/badge/кодексов-23-00afca?style=for-the-badge)](#-что-внутри)
[![laws](https://img.shields.io/badge/законов-15-00afca?style=for-the-badge)](#-что-внутри)
[![source](https://img.shields.io/badge/источник-adilet.zan.kz-fec50c?style=for-the-badge)](https://adilet.zan.kz)
[![license](https://img.shields.io/badge/license-MIT-2ea043?style=for-the-badge)](LICENSE)

[![Claude Code](https://img.shields.io/badge/Claude_Code-плагин-d97757?style=flat-square&logo=anthropic&logoColor=white)](#claude-code)
[![Codex](https://img.shields.io/badge/Codex-скиллы-412991?style=flat-square&logo=openai&logoColor=white)](#codex-cursor-gemini-cli-и-другие-агенты)
[![ChatGPT](https://img.shields.io/badge/ChatGPT-Custom_GPT-10a37f?style=flat-square&logo=openai&logoColor=white)](#chatgpt-и-claudeai)
[![Python](https://img.shields.io/badge/Python_3-без_зависимостей-3776ab?style=flat-square&logo=python&logoColor=white)](#-найти-статью-самому)

[Установка](#-установка) · [Скиллы](#-скиллы) · [Пример](#-как-это-выглядит) · [Что внутри](#-что-внутри) · [English](#-in-english)

</div>

---

## 💡 Зачем

Спросите обычный чат «какой штраф за…» по казахстанскому праву, и он уверенно назовёт статью, которой нет, или процитирует редакцию пятилетней давности.

**kz-legal решает это так:**

- 📚 **Полные тексты внутри.** 22 действующих кодекса РК (Гражданский — в двух файлах), 15 ключевых законов и Правила маркировки онлайн-рекламы с adilet.zan.kz, редакции на конец 2026 года.
- 🔍 **Сначала открыть, потом цитировать.** Ассистенту запрещено называть статью, пока он не открыл её текст.
- 🧭 **Тематические чек-листы.** Персональные данные, реклама и блогеры, оферта, стартапы: что проверять и где типичные ошибки.
- 🚫 **Честно о пробелах.** Если нормы нет в наборе, ассистент так и скажет: «не проверено по тексту, сверить на adilet».

**Кому:** стартапам, продуктовым командам, маркетологам, блогерам, юристам и разработчикам, которые работают с Казахстаном.

---

## 🚀 Установка

### Claude Code

```text
/plugin marketplace add kaashyyn/kz-legal-skills
/plugin install kz-legal@kz-legal
```

Перезапустите Claude Code и просто задайте вопрос о законе РК: скилл включится сам. Вызвать вручную: `/kz-legal:kz-legal-review`.

### Codex, Cursor, Gemini CLI и другие агенты

```bash
git clone https://github.com/kaashyyn/kz-legal-skills
cd kz-legal-skills
bash install.sh codex                 # Codex: ~/.agents/skills и ~/.codex/skills
bash install.sh claude                # Claude Code без плагинов: ~/.claude/skills
bash install.sh <папка-скиллов>       # любой агент, который читает SKILL.md
```

Тексты законов и скрипт ставятся один раз в `~/.kz-legal`.

### ChatGPT и Claude.ai

1. Скачайте **`kz-legal-chatgpt.zip`** со [страницы релизов](https://github.com/kaashyyn/kz-legal-skills/releases/latest): в архиве 13 тематических файлов со всеми кодексами и законами.
2. **ChatGPT:** Explore GPTs → Create → Configure. В поле *Instructions* вставьте текст из [`chatgpt/instructions.md`](chatgpt/instructions.md), в *Knowledge* загрузите 13 файлов `.md` из архива.
   **Claude.ai:** создайте Project, вставьте тот же текст в инструкции проекта и добавьте файлы в знания проекта.
3. Задавайте вопросы о праве РК в этом GPT или проекте.

Собрать архив самому: `python3 plugins/kz-legal/scripts/chatgpt_bundle.py`.

---

## 🧩 Скиллы

| Скилл | Когда срабатывает | Пример запроса |
| --- | --- | --- |
| ⚖️ `kz-legal-review` | **Любой вопрос о праве РК** и общая проверка документа; распределяет по темам | «Какой штраф за работу без кассового аппарата?» · «Проверь нашу оферту по закону РК» |
| 🔐 `kz-personal-data` | Персональные данные: согласия, серверы, передача за границу, удаление | «Можно ли хранить данные клиентов на серверах в Германии?» |
| 📣 `kz-ads-influencers` | Реклама и блогеры: маркировка, запрещённые товары, договор с блогером | «Правильно ли блогер отметил рекламу в этом посте?» |
| 🧾 `kz-consumer-offer` | Оферта, подписка, тарифы, возвраты, права покупателя | «Что в нашей оферте нарушает права потребителей?» |
| 🚀 `kz-startup` | ТОО и доли кофаундеров, инвестиции, команда, права на код, налоги и Astana Hub, продукт с ИИ | «Кому принадлежит код, если его писали фрилансеры до регистрации ТОО?» |

---

## 👀 Как это выглядит

> **Вопрос:** Хотим взять разработчика на полный день, но оформить по договору ГПХ, а не трудовому. Так можно?

> **Ответ:**
> **Нет, если в договоре есть хотя бы один признак трудового.** Полный рабочий день, график, должность, ежемесячная оплата за время — это признаки трудового договора.
>
> **Норма:** Трудовой кодекс РК, ст. 26 п. 1-1: «Не допускается заключение с физическим лицом гражданско-правового договора, если в нем присутствует хотя бы один из отличительных признаков трудового договора, предусмотренных статьей 27 настоящего Кодекса».
>
> **Что делать:** оформить трудовой договор (ст. 28). Если нужен именно ГПХ, оплачивайте результат (функцию, релиз), а не время, и не задавайте график. Отдельно пропишите передачу прав на код: у подрядчика по ГПХ они не переходят к компании автоматически.
>
> *Трудовой кодекс в редакции на 06.09.2026. Это не юридическая консультация.*

Для документа ассистент выдаёт отчёт: находки с уровнем риска, статья с цитатой, последствия по КоАП и готовая правка текста.

---

## 📚 Что внутри

Полные тексты сняты с официального **adilet.zan.kz** 11.12.2026. У каждого файла в шапке есть дата последнего изменения из карточки акта.

<details>
<summary><b>23 кодекса</b></summary>

| id | Кодекс |
| --- | --- |
| `gk-general` · `gk-special` | Гражданский (Общая и Особенная части) |
| `entrepreneur` | Предпринимательский |
| `tax` | Налоговый (2025 г., в силе с 01.01.2026) |
| `labor` | Трудовой |
| `koap` | Об административных правонарушениях |
| `digital` | Цифровой |
| `gpk` · `appk` | Гражданский процессуальный · Административный процедурно-процессуальный |
| `uk` · `upk` · `uik` | Уголовный · Уголовно-процессуальный · Уголовно-исполнительный |
| `family` | О браке (супружестве) и семье |
| `social` | Социальный |
| `health` | О здоровье народа и системе здравоохранения |
| `budget` · `customs` · `construction` | Бюджетный · О таможенном регулировании · Строительный |
| `land` · `water` · `forest` · `eco` · `subsoil` | Земельный · Водный · Лесной · Экологический · О недрах и недропользовании |

</details>

<details>
<summary><b>15 законов и правила маркировки рекламы</b></summary>

| id | Закон |
| --- | --- |
| `pd` | О персональных данных и их защите |
| `ads` · `platforms` · `ad-marking-rules` | О рекламе · Об онлайн-платформах и онлайн-рекламе · Правила маркировки онлайн-рекламы |
| `consumer` | О защите прав потребителей |
| `ai` | Об искусственном интеллекте |
| `llp` · `jsc` · `registration` | О ТОО · Об АО · О госрегистрации юрлиц |
| `copyright` · `patent` · `trademarks` | Об авторском праве · Патентный · О товарных знаках |
| `payments` · `currency` · `venture` | О платежах · О валютном регулировании · Об инвестиционных и венчурных фондах |
| `languages` | О языках |

</details>

**Чего нет:** других законов (о связи, о бухучёте, о миграции и т. д.), подзаконных актов (кроме правил маркировки) и актов МФЦА. На такие вопросы ассистент отвечает «не проверено по тексту».

---

## 🔎 Найти статью самому

Без AI, нужен только Python 3:

```bash
python3 plugins/kz-legal/scripts/article.py --list                # все акты и редакции
python3 plugins/kz-legal/scripts/article.py gk-special 683        # ГК: договор возмездного оказания услуг
python3 plugins/kz-legal/scripts/article.py tax 738               # льготы участников Astana Hub
python3 plugins/kz-legal/scripts/article.py koap --find "кассов"  # найти слово в КоАП
```

---

## 🔄 Обновление

Законы меняются. `bash plugins/kz-legal/scripts/update_laws.sh` сравнивает даты редакций с зеркалом zakon.uchet.kz. Дату можно сверить и вручную: поле «Дата последнего изменения» в карточке акта на adilet. После обновления текста перечитайте пункты скиллов, которые ссылаются на изменённые статьи.

Нашли устаревшую норму или ошибку в чек-листе? [Откройте issue](https://github.com/kaashyyn/kz-legal-skills/issues) или pull request.

---

> [!IMPORTANT]
> kz-legal — помощник для предварительной проверки, а не юридическое заключение. Важные решения согласуйте с юристом, практикующим в РК.

**Лицензия:** код и скиллы — [MIT](LICENSE). Тексты законов — официальные документы РК, они не являются объектами авторского права (ст. 8 Закона «Об авторском праве и смежных правах»).

---

## 🌐 In English

**kz-legal** gives Claude, Codex, ChatGPT and other AI agents the full text of **all 23 Kazakhstan codes in force and 15 key laws** (in Russian, from the official adilet.zan.kz), plus skills for personal data, advertising and influencers, consumer protection and startups (company setup, founder equity, hiring, IP, taxes, Astana Hub, AI). The agent must open and quote the actual article before citing it.

- **Claude Code:** `/plugin marketplace add kaashyyn/kz-legal-skills`, then `/plugin install kz-legal@kz-legal`
- **Codex and other agents:** `bash install.sh codex` or `bash install.sh <skills-folder>`
- **ChatGPT / Claude.ai:** download `kz-legal-chatgpt.zip` from Releases, paste `chatgpt/instructions.md` into the GPT or Project instructions and upload the 13 files as knowledge.

Not legal advice.

<div align="center">
<sub>Сделано <a href="https://github.com/kaashyyn">@kaashyyn</a> в Алматы 🇰🇿</sub>
</div>
